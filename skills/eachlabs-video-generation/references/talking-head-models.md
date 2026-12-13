# Talking-head / lip-sync parameter tables (abridged extract)

Extrato fiel da referência upstream `references/MODELS.md` do repositório
https://github.com/eachlabs/skills (skill `eachlabs-video-generation`), lido em
2026-12-11. Só os modelos de talking head, lip sync, motion control e os
image-to-video com áudio nativo mais úteis para personagens falantes. Todos os
modelos usam version `0.0.1`. Antes de criar uma prediction, valide o schema
vivo com `GET https://api.eachlabs.ai/v1/models/<slug>`.

## Bytedance | Omnihuman v1.5

**Slug:** `bytedance-omnihuman-v1-5`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `prompt` | string | No | — | — | The text prompt used to guide the video generation. |
| `image_url` | string | Yes | — | — | The URL of the image used to generate the video |
| `audio_url` | string | Yes | — | — | The URL of the audio file to generate the video. Audio must be under 30s long for 1080p generation and under 60s long for 720p. |
| `turbo_mode` | boolean | No | `"False"` | — | Generate a video at a faster rate with a slight quality trade-off. |
| `resolution` | string | No | `"1080p"` | 720p,1080p | The resolution of the generated video. Defaults to 1080p. 720p generation is faster. |

## Infinitalk | Image to Video

**Slug:** `infinitalk-image-to-video`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `image_url` | string | Yes | — | — | URL of the input image. If the input image does not match the chosen aspect ratio, it is resized and center cropped. |
| `audio_url` | string | Yes | — | — | The URL of the audio file. |
| `prompt` | string | Yes | — | — | The text prompt to guide video generation. |
| `mask_image` | string | No | — | — | Optional mask image to specify the person in the image to animate. |
| `resolution` | string | No | `"720p"` | 480p,720p | Resolution of the video to generate. Must be either 480p or 720p. |
| `seed` | integer | No | — | — | Random seed for reproducibility. If None, a random seed is chosen. |

## Creatify | Aurora

**Slug:** `creatify-aurora`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `image_url` | string | Yes | — | — | The URL of the image file to be used for video generation. |
| `audio_url` | string | Yes | — | — | The URL of the audio file to be used for video generation. |
| `prompt` | string | No | — | — | A text prompt to guide the video generation process. |
| `guidance_scale` | number | No | `"1"` | — | Guidance scale to be used for text prompt adherence. |
| `audio_guidance_scale` | number | No | `"2"` | — | Guidance scale to be used for audio adherence. |
| `resolution` | string | No | `"720p"` | 480p,720p | The resolution of the generated video. |

## Kling | Avatar | v2 | Standard

**Slug:** `kling-avatar-v2-standard`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `image_url` | string | Yes | — | — | The URL of the image to use as your avatar |
| `audio_url` | string | Yes | — | — | The URL of the audio file. |
| `prompt` | string | No | `"."` | — | The prompt to use for the video generation. |

## Kling | Avatar | v2 | Pro

**Slug:** `kling-avatar-v2-pro`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `image_url` | string | Yes | — | — | The URL of the image to use as your avatar |
| `audio_url` | string | Yes | — | — | The URL of the audio file. |
| `prompt` | string | No | `"."` | — | The prompt to use for the video generation. |

## Kling | v2.6 | Pro | Motion Control

**Slug:** `kling-v2-6-pro-motion-control`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `prompt` | string | No | — | — | — |
| `image_url` | string | Yes | — | — | Reference image URL. The characters, backgrounds, and other elements in the generated video are based on this reference image. |
| `video_url` | string | Yes | — | — | Reference video URL. The character actions in the generated video will be consistent with this reference video. |
| `keep_original_sound` | boolean | No | `"True"` | — | Whether to keep the original sound from the reference video. |
| `character_orientation` | string | Yes | — | image,video | Controls whether the output character's orientation matches the reference image or video. |

## ByteDance | Seedance 2.0 | Image to Video | Fast

**Slug:** `bytedance-seedance-2-0-image-to-video-fast`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `prompt` | string | Yes | — | — | Motion / action the video should perform, plus optional quoted dialogue. |
| `image_url` | string | Yes | — | JPEG/PNG/WebP, max 30 MB, HTTPS | Starting frame. |
| `end_image_url` | string | No | — | JPEG/PNG/WebP, max 30 MB, HTTPS | Final frame; model interpolates between `image_url` and this. |
| `resolution` | string | No | `"720p"` | 480p,720p | 480p = faster/cheaper, 720p = balanced. |
| `duration` | string | No | `"auto"` | auto,4,5,6,7,8,9,10,11,12,13,14,15 | Clip length in seconds, or `auto`. |
| `aspect_ratio` | string | No | `"auto"` | auto,21:9,16:9,4:3,1:1,3:4,9:16 | `auto` infers from the input image. |
| `generate_audio` | boolean | No | `"True"` | — | Synchronized SFX, ambience, and lip-synced speech. Cost unchanged either way. |
| `seed` | string | No | — | — | Reproducibility hint — results may still drift slightly. |

Pricing (upstream, na data da leitura): 480p $0.1129/sec, 720p $0.2419/sec. Typical runtime ~150s.

## Wan | v2.6 | Reference to Video (consistência de personagem por vídeo de referência)

**Slug:** `wan-v2-6-reference-to-video`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `prompt` | string | Yes | — | — | Use @Video1, @Video2, @Video3 to reference subjects from your videos. Works for people, animals, or objects. |
| `video_urls` | array | Yes | — | — | Reference videos for subject consistency (1-3 videos). Reference in prompt as @Video1, @Video2, @Video3. |
| `aspect_ratio` | string | No | `"16:9"` | 16:9,9:16,1:1,4:3,3:4 | The aspect ratio of the generated video. |
| `resolution` | string | No | `"1080p"` | 720p,1080p | Video resolution tier. R2V only supports 720p and 1080p (no 480p). |
| `duration` | string | No | `"5"` | 5,10 | Duration of the generated video in seconds. R2V supports only 5 or 10 seconds (no 15s). |
| `negative_prompt` | string | No | — | — | Negative prompt to describe content to avoid. Max 500 characters. |
| `enable_prompt_expansion` | boolean | No | `"True"` | — | Whether to enable prompt rewriting using LLM. |
| `multi_shots` | boolean | No | `"True"` | — | When true (default), enables intelligent multi-shot segmentation for coherent narrative videos with multiple shots. |
| `seed` | integer | No | — | — | Random seed for reproducibility. If None, a random seed is chosen. |
| `enable_safety_checker` | boolean | No | `"True"` | — | If set to true, the safety checker will be enabled. |

## XAI | Grok Imagine | Text to Video (rota gratuita usada por criadores BR de frutas falantes)

**Slug:** `xai-grok-imagine-text-to-video`

| Parameter | Type | Required | Default | Options / Constraints | Description |
| --- | --- | --- | --- | --- | --- |
| `prompt` | string | Yes | — | — | Text description of the desired video. |
| `duration` | integer | No | `"6"` | — | Video duration in seconds. |
| `aspect_ratio` | string | No | `"16:9"` | 16:9,4:3,3:2,1:1,2:3,3:4,9:16 | Aspect ratio of the generated video. |
| `resolution` | string | No | `"720p"` | 480p,720p | Resolution of the output video. |

Ver também a skill `grok-media` (já instalada) para o uso do Grok Imagine direto pela API xAI e pelo app gratuito.
