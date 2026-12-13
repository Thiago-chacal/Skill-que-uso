"""Retarget FreeMoCap/MediaPipe -> rig 2D do Kael (personagem.py).

Entrada: landmarks.npy (frames, 553, 3) do skellytracker
  ordem: 33 body (PoseLandmark) + 21 mao dir + 21 mao esq + 478 face.
  Coordenadas normalizadas (x,y em 0..1 do frame; z profundidade rel.).
Saida: poses no formato de personagem.pose(): alvos mao_e/mao_d/pe_e/pe_d
  relativos ao quadril (escala 1: pe no chao = y+300, peito = y-128),
  inclina (rad), agacha (px), cabeca (rad).

Uso: retarget_kael.py landmarks.npy largura altura saida.json [--fps 6]
"""
import json
import sys

import numpy as np

# indices PoseLandmark (mediapipe holistic)
NOSE, L_EAR, R_EAR = 0, 7, 8
L_SH, R_SH, L_EL, R_EL, L_WR, R_WR = 11, 12, 13, 14, 15, 16
L_HIP, R_HIP, L_KNEE, R_KNEE, L_ANK, R_ANK = 23, 24, 25, 26, 27, 28


def interp_nan(a):
    """Interpola NaN por coluna (tempo)."""
    a = a.copy()
    t = np.arange(len(a))
    for c in range(a.shape[1]):
        col = a[:, c]
        ok = ~np.isnan(col)
        if ok.sum() >= 2:
            a[:, c] = np.interp(t, t[ok], col[ok])
        elif ok.sum() == 1:
            a[:, c] = col[ok][0]
        else:
            a[:, c] = 0.0
    return a


def smooth(a, win=5):
    if win <= 1 or len(a) < win:
        return a
    k = np.ones(win) / win
    pad = np.pad(a, ((win // 2, win // 2), (0, 0)), mode="edge")
    return np.stack([np.convolve(pad[:, c], k, mode="valid")
                     for c in range(a.shape[1])], axis=1)


def retarget(landmarks, width, height, fps=6.0):
    body = landmarks[:, :33, :2].copy()
    if np.nanmax(np.abs(body)) <= 1.5:  # normalizado 0..1; recorder ja da px
        body[:, :, 0] *= width
        body[:, :, 1] *= height
    flat = interp_nan(body.reshape(len(body), -1)).reshape(body.shape)
    flat = smooth(flat.reshape(len(body), -1), 5).reshape(body.shape)

    hip_c = (flat[:, L_HIP] + flat[:, R_HIP]) / 2
    sh_c = (flat[:, L_SH] + flat[:, R_SH]) / 2
    torso = np.linalg.norm(sh_c - hip_c, axis=1)
    scale = 128.0 / np.median(torso[torso > 0])  # peito a 128px do quadril

    # proporcoes chibi do rig != humano: bracos escalam pelo tronco,
    # pernas pela perna (pe em pe = y+300)
    leg_vert_px = (flat[:, L_ANK, 1] + flat[:, R_ANK, 1]) / 2 - hip_c[:, 1]
    leg_scale = 300.0 / np.median(leg_vert_px[leg_vert_px > 0])

    def rel(idx, s=None):
        return (flat[:, idx] - hip_c) * (scale if s is None else s)

    inclina = np.arctan2(sh_c[:, 0] - hip_c[:, 0],
                         -(sh_c[:, 1] - hip_c[:, 1]))
    ear_vec = flat[:, R_EAR] - flat[:, L_EAR]
    cabeca = np.arctan2(ear_vec[:, 1], np.abs(ear_vec[:, 0]))
    agacha = np.clip(300.0 - leg_vert_px * leg_scale, 0, 140)

    poses = []
    for i in range(len(flat)):
        poses.append({
            "frame": i, "t": round(i / fps, 3),
            "mao_e": [round(float(v), 1) for v in rel(R_WR)[i]],  # espelho: esquerda da pessoa = direita da tela
            "mao_d": [round(float(v), 1) for v in rel(L_WR)[i]],
            "pe_e": [round(float(v), 1) for v in rel(R_ANK, leg_scale)[i]],
            "pe_d": [round(float(v), 1) for v in rel(L_ANK, leg_scale)[i]],
            "inclina": round(float(inclina[i]), 3),
            "agacha": round(float(agacha[i]), 1),
            "cabeca": round(float(cabeca[i]), 3),
            "expr": "neutro", "pulo": 0.0,
        })
    return poses, float(scale)


if __name__ == "__main__":
    npy, w, h, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    fps = float(sys.argv[sys.argv.index("--fps") + 1]) if "--fps" in sys.argv else 6.0
    lm = np.load(npy)
    poses, scale = retarget(lm, w, h, fps)
    json.dump({"fonte": npy, "frames": len(poses), "fps": fps,
               "escala_px_por_unidade": scale, "poses": poses},
              open(out, "w"), ensure_ascii=False, indent=1)
    print(f"{len(poses)} poses -> {out} (escala {scale:.3f})")
    print("exemplo frame 100:", poses[min(100, len(poses) - 1)])
