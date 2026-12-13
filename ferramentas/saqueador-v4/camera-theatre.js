// Câmera V4 autorada em keyframes Theatre.js (@theatre/core 0.7.2, Apache-2.0).
// Timeline global de 137.254s; seek determinístico: sequence.position = t.
// Zoom/pan por cena (push-in, punch-in no impacto, tracking, pull-back),
// sempre zoom >= 1.015 quando há pan (sem revelar borda).
import { getProject, types } from '@theatre/core';

const kf = (id, position, value, handles = [0.42, 0, 0.58, 1]) => ({
  id, position, connectedRight: true, handles, value,
});
const track = (name, keyframes) => ({ type: 'BasicKeyframedTrack', __debugName: name, keyframes });
const objeto = (tracks) => ({
  trackData: Object.fromEntries(Object.entries(tracks).map(([p, k]) => [`t_${p}`, track(p, k)])),
  trackIdByPropPath: Object.fromEntries(Object.keys(tracks).map((p) => [`["${p}"]`, `t_${p}`])),
});

// Inícios das 17 cenas (duracoes.js) e desenho de câmera por cena.
// [tempo, zoom, panX, panY]
const CAM = [
  [0, 1.10, 0, 10], [3.6, 1.04, 0, 0], [7.318, 1.13, -14, 6],          // gancho: abre e punch no Nv99
  [9.5, 1.05, 18, 0], [12.2, 1.12, 10, 4], [15.421, 1.06, 0, 0],       // chefão: acompanha golpe/banner
  [17.0, 1.07, 0, 0], [17.55, 1.15, 0, 8], [19.5, 1.08, 0, 4], [22.096, 1.05, 0, 0], // traição: punch no golpe
  [24.5, 1.06, -22, 0], [28.0, 1.06, 22, 0], [30.556, 1.05, 0, 0],     // loot: pan pelo grupo
  [33.0, 1.08, 0, 14], [35.8, 1.13, 0, 20], [37.587, 1.06, 0, 6],      // pedra: push lento p/ baixo
  [40.5, 1.04, 0, 0], [44.0, 1.04, 0, 0], [46.047, 1.05, 0, 0],      // renasce: abre p/ memória
  [48.0, 1.04, 0, 0], [50.6, 1.04, 0, 0], [52.649, 1.05, 0, 0],     // caça: tracking dos golpes
  [55.5, 1.05, -20, 0], [59.0, 1.08, 14, 2], [61.824, 1.06, 0, 0],     // acampamento: segue o goblin
  [64.0, 1.08, -10, 4], [66.8, 1.13, 12, 4], [69.498, 1.07, 0, 0],     // armadilha: push no xamã
  [71.5, 1.09, 10, 2], [74.0, 1.07, -8, 4], [76.2, 1.13, 0, 8], [77.314, 1.08, 0, 2], // luta: punch na quebra
  [80.0, 1.10, -8, 10], [83.0, 1.06, 0, 2], [84.704, 1.07, 0, 0],      // queda: fecha e reabre
  [87.0, 1.09, 10, 0], [90.8, 1.14, 6, 4], [92.236, 1.08, 0, 0],       // saqueador: push no SIM
  [95.0, 1.08, -12, 2], [98.5, 1.06, 10, 2], [100.55, 1.16, 14, 6], [103.126, 1.07, 0, 0], // golpe: dolly + punch impacto
  [106.5, 1.05, 0, 0], [111.0, 1.08, 0, 4], [114.086, 1.05, 0, 0],     // drops: abre pros cartões
  [116.5, 1.04, 0, 0], [119.5, 1.04, 0, 0], [121.404, 1.06, 0, 0],  // poder roubado: segue a esfera
  [124.0, 1.08, 0, 6], [127.2, 1.12, 0, 10], [128.65, 1.07, 0, 2],     // uivo: push nos olhos
  [131.0, 1.04, 0, 0], [134.5, 1.04, 0, 0], [137.254, 1.04, 0, 0],     // escolha: settle final
];
const pista = (idx) => CAM.map((c, i) => kf(`k${idx}_${i}`, c[0], c[idx]));

const state = {
  sheetsById: {
    Filme: {
      staticOverrides: { byObject: {} },
      sequence: {
        type: 'PositionalSequence', length: 137.254, subUnitsPerUnit: 60,
        tracksByObject: {
          Camera: objeto({ zoom: pista(1), panX: pista(2), panY: pista(3) }),
        },
      },
    },
  },
  definitionVersion: '0.4.0', revisionHistory: [],
};

const project = getProject('SaqueadorV4', { state });
const sheet = project.sheet('Filme');
const camera = sheet.object('Camera', {
  zoom: types.number(1.05, { range: [1, 1.3] }),
  panX: types.number(0, { range: [-80, 80] }),
  panY: types.number(0, { range: [-80, 80] }),
});

export const cameraPronta = project.ready;
export function cameraEm(t) {
  sheet.sequence.position = Math.min(Math.max(t, 0), 137.254);
  const v = camera.value;
  return { zoom: 1 + (v.zoom - 1) * .68, panX: v.panX * .8, panY: v.panY * .8 };
}
