[Original](https://kie.ai/changelog)

Kie.ai API changelog. 163 entries on 9 pages, 2025-07-15 — 2026-12-18. Rendered in headless Chromium 2026-12-21T11:17:05+00:00; every entry converted with pandoc in page order.

---

2026-12-18

General API

### 📢 Ideogram 4.6 Dev Now Available on KIE — Text-to-Image and Image Editing up to 4K

https://docs.kie.ai/market/ideogram/v4-6-dev-text-to-image

Dear developers and creators,

Ideogram 4.6 Dev is now available on KIE. 🎨 Generate images from a prompt or edit an existing picture, with clear in-image lettering for posters, signs and labels, and output up to 4K.

🌟 Key Features

- Two workflows — Text-to-Image and Image Edit
- Sizes — auto, six presets (square, portrait and landscape), or any custom width × height from 256 to 4096 px in steps of 32
- 4K output — Choose a custom size larger than 2048×2048
- Prompt expansion — On by default for Text-to-Image; turn it off for much faster generation when your prompt is already detailed
- Multi-image editing — Edit one image with up to 4 reference images; auto size keeps the original dimensions
- Long prompts — Up to 5,000 characters, with an optional seed for repeatable results

🚀 Get Started

- Text to Image — ideogram/v4-6-dev-text-to-image
- Image Edit — ideogram/v4-6-dev-edit
- Try it now: <https://kie.ai/ideogram-v4-6-dev>

Create your next poster or product shot with Ideogram 4.6 Dev on KIE today. ✨

---

2026-12-18

General API

### 📢 Muse Video 2.0 Now Available on KIE — Cinematic Clips With Sound, Shot by Shot

Dear developers and creators,

Muse Video 2.0 has landed on KIE. 🎬 Meta's video model turns a prompt and your references into cinematic scenes with synchronized dialogue and sound effects.

One model, one endpoint: your inputs decide the job, from a prompt alone or a first frame to reference images, videos and audio, a video to edit or a clip to continue. Each request makes one 720p clip of 4 to 30 seconds with sound.

🌟 Key Features • Native sound — Dialogue and effects generated in sync with the picture • Consistent characters — Up to 20 reference images for faces, products, places, a style or the first frame • Video references — Up to 5 reference videos per request • Voice and music references — Up to 5 audio clips to match a voice or reuse a song • Video editing — Restyle a clip, add, remove or replace objects, or change the camera move • Shot-to-shot extension — Continue a clip from its final frame, describing only what happens next

🚀 Get Started • Create, edit and extend — muse/video-2-0

Direct your next scene with Muse Video 2.0 on KIE today. ✨

---

2026-12-17

General API

### 🚀 HappyWan Prime Now Supports 4K and HDR on KIE — Up to 4096 × 2160 Video

https://docs.kie.ai/market/happywan/video-prime

Dear developers and creators,

HappyWan Prime on KIE now generates video in 4K and can output HDR. 🎬 Pick 4K for frames up to 4096 × 2160, then switch on HDR for a wider dynamic range, all through the request you already use.

✨ What's New

- 4K output — A new resolution alongside 480P, 720P and 1080P
- HDR output — Set dynamic_range to hdr at 4K; sdr stays the default
- Cinema frames — UHD (3840 × 2160) and DCI (4096 × 2160) at 4K for text-to-video and reference-to-video, plus 4:3, 1:1, 3:4, 9:16 and 21:9
- 10-bit color — 4K video is encoded as 10-bit H.265 (HEVC)

🚀 Get Started

- 4K — Call happywan/video-prime with resolution set to 4K
- HDR — Add dynamic_range set to hdr; HDR is available at 4K
- Format — 4K output is MP4 with H.265 (HEVC); make sure your player or pipeline supports it
- Try it now: <https://kie.ai/happywan>

Bring 4K detail and HDR to your next HappyWan Prime video on KIE today. ✨

---

2026-12-16

General API

### 📢 Kling 4.5 Preview Now Available on KIE — 45-Second Videos With Native Audio

Dear developers and creators,

Kling 4.5 Preview has landed on KIE. 🎬 The preview release of Kling 4.5 generates up to 45 seconds of video in a single pass, with dialogue, music and sound effects generated together with the picture.

Start from a text prompt or from a start frame with an optional end frame.

🌟 Key Features

- Long takes — Any whole number of seconds from 3 to 45, or let the model take the length from your prompt
- Two ways to start — Text-to-Video, and Image-to-Video with a start frame and an optional end frame
- Resolutions — 480p or 1080p
- Aspect ratios — 21:9, 16:9, 4:3, 1:1, 3:4 and 9:16 for Text-to-Video, or auto to follow your prompt
- Long prompts — Up to 52,000 characters of English text
- Native audio — Generated with every video

🚀 Get Started

- Text to Video — kling-4.5-preview/text-to-video
- Image to Video — kling-4.5-preview/image-to-video
- Try it now: <https://kie.ai/kling-4-5>

Tell a longer story in one take with Kling 4.5 Preview on KIE. ✨

---

2026-12-16

General API

### 📢 Seed3D 3.0 Now Available on KIE — Turn Photos Into 3D Models With Up to 8K Textures

https://docs.kie.ai/market/bytedance/seed3d-3-0-image-to-3d

Dear developers and creators,

🧊 Seed3D 3.0 from ByteDance Seed is now available on KIE. Give it one photo of an object, or up to six views, and get back a 3D model with PBR textures or a clean untextured mesh.

🌟 Key Features

- Multi-view input — One front photo is enough; add back, left, right, top and bottom views to rebuild the hidden sides
- Five geometry levels — low, medium, high, xhigh and ultra, with optional micro or smooth detail from high up
- PBR textures — 4K or 8K, or turn texture off for an untextured model
- Face count control — Set a target face count within the range of each geometry level
- Seven formats — GLB, OBJ, FBX, USD, USDZ and 3MF, plus STL for untextured models, delivered as a ZIP
- Mesh to Texture — Paint your own GLB mesh from photos in 4K or 8K, with an option to keep its UV coordinates

🚀 Get Started

- Image to 3D — bytedance/seed3d-3-0-image-to-3d
- Mesh to Texture — bytedance/seed3d-3-0-mesh-to-texture
- Try it now: <https://kie.ai/seed3d-3-0>

Turn a single photo into a 3D asset with Seed3D 3.0 on KIE. ✨

---

2026-12-15

General API

### 🚀 DeepSeek V4.1 Flash Upgraded to 1214 on KIE — Stronger Agent and Coding Performance

https://docs.kie.ai/market/deepseek-v4-1-flash

Dear developers and creators,

DeepSeek V4.1 Flash on KIE now runs the 1214 update, released by DeepSeek on December 14, 2026. 🚀 It is a drop-in upgrade: the model ID, endpoints and request format stay the same, so existing integrations keep working without any changes.

According to DeepSeek, the 1214 update brings substantial gains on agentic, coding and research-math benchmarks over the 1017 version, with total output length comparable to 1017.

✨ What's New

- Terminal-Bench 4.1 — 61.1, up from 39.2 on the 1017 version
- Terminal-Bench Science 0.1 — 46.5, up from 11.3
- SWE-sweep — 13.1, up from 4.9
- THU-ResearchMath — 65.7, up from 42.7
- Same model ID — deepseek-v4-1-flash, no code changes needed

🚀 Get Started

- Keep calling deepseek-v4-1-flash on your current endpoint
- Try it now: <https://kie.ai/deepseek-v4-1-flash>

Upgrade your agents and coding workflows with DeepSeek V4.1 Flash 1214 on KIE today. ✨

---

2026-12-15

General API

### 📢 V6.1 and V6.1 Wild Now Available on KIE — Crisper Vocals, More Control

https://docs.kie.ai/suno-api/generate-music

Dear developers and creators,

V6.1 and V6.1 Wild are now available through the Music API on KIE. 🎵 Built on the same foundation as V6, V6.1 brings clearer vocals and instrumentals, more accurate pronunciation across languages, and consistent quality from start to finish, even in longer songs.

They work just like V6 and V6 Wild: same parameters, same endpoints. Existing requests are unaffected.

🌟 Key Features

- V6.1 — Follows detailed prompts, MIDI and bracketed production cues more closely, with less stem bleed
- V6.1 Wild — The same core improvements, with more varied melodies between takes and better results in niche genres
- Works everywhere V6 does — Generate, Extend, Cover, Mashup, Replace Section, Add Vocals, Add Instrumental, Sounds and Max Mode
- MIDI input — midi_urls (Simple Mode) runs on V6_1, V6_1_WILD or V6_WILD; other models switch to V6_WILD
- Speech model choice — Generate Speech takes an optional model: V6_MINI (default), V6, V6_WILD, V6_1 or V6_1_WILD

🚀 Get Started

- Set model to V6_1 or V6_1_WILD in the createTask input
- Docs: <https://docs.kie.ai/suno-api/generate-music>
- Try it now: <https://kie.ai/suno-api?model=ai-music-api%2Fgenerate>

Start making music with V6.1 on KIE now. ✨

---

2026-12-15

General API

### 📢 PixVerse V7 Now Available on KIE — 60-Second Videos in Up to 2K With Audio

https://docs.kie.ai/market/pixverse/v7-text-to-video

Dear developers and creators,

PixVerse V7 has landed on KIE. 🎬 The newest model in PixVerse's V series generates videos from 3 to 60 seconds at up to 2K, with optional sound generated together with the picture.

Start from a prompt, bring a single image to life, or combine reference images, videos and audio to steer how subjects look, how the camera moves and how the action keeps time.

🌟 Key Features

- Three workflows — Text-to-Video, Image-to-Video and Reference-to-Video
- Long takes — Any whole number of seconds from 3 to 60
- Resolution — 480p, 720p, 1080p or 2K
- Mixed references — Up to 30 images, 5 videos and 5 audio clips, each called by name in the prompt with @name
- Aspect ratios — 16:9, 4:3, 3:2, 21:9, 1:1, 9:16, 3:4 and 2:3, plus auto for Reference-to-Video; Image-to-Video follows the source image
- Native audio — On by default and can be turned off

🚀 Get Started

- Text to Video — pixverse-v7/text-to-video
- Image to Video — pixverse-v7/image-to-video
- Reference to Video — pixverse-v7/reference-to-video
- Try it now: <https://kie.ai/pixverse-v7>

Direct your next 60-second scene with PixVerse V7 on KIE today. ✨

---

2026-12-14

General API

### 🚀 Suno API: Max Mode — More Consistent Vocals and Style, Start to Finish

https://docs.kie.ai/suno-api/generate-music

Dear developers and creators,

Max Mode is now available through the Suno API on KIE. 🎵 Turn it on and each song gets more compute, keeping vocals and style consistent from the first bar to the last.

It is one optional parameter, off by default, on the music endpoints you already use. Leave it out and nothing changes.

✨ What's New

- One switch — Set max_mode to true in the createTask input (maxMode on the legacy /api/v1 endpoints)
- Generate Music — Custom Mode only (custom_mode set to true); Simple Mode is not supported
- More endpoints — Extend Music, Upload and Extend Audio, Upload and Cover Audio, Mashup, Replace Music Section, Add Vocals and Add Instrumental
- Models — V6, V6_MINI and V6_WILD
- Not available for — Sounds, Speech, stem separation, WAV conversion, MIDI and music video

🚀 Get Started

- Results arrive through callBackUrl, or poll recordInfo, exactly as before
- Docs: <https://docs.kie.ai/suno-api/generate-music>
- Try it now: <https://kie.ai/suno-api?model=ai-music-api%2Fgenerate>

Give your next track a more consistent performance with Max Mode on KIE. ✨

---

2026-12-12

General API

### 📢 GPT-6.3 Astra Now Available on KIE — OpenAI's Newest Frontier Model for Hard Problems

https://docs.kie.ai/market/chat/gpt-6-3-astra

Dear developers and creators,

GPT-6.3 Astra has landed on KIE. 💬 The newest model in OpenAI's frontier Astra line is built for the hardest coding, research and professional work, and scores 67.3% on Terminal-Bench 4.1, per OpenAI.

It runs on the same OpenAI Responses-compatible endpoint as GPT-6.2 Astra, so moving an existing integration over is a one-line model change.

🌟 Key Features

- Huge context — 1,050,000 tokens, with up to 922,000 input and 128,000 output tokens, per OpenAI
- Flexible input — Text, images (URL or base64) and files in one message
- Reasoning control — low, medium, high, xhigh or max effort
- Tools — Web search and function calling
- Structured output — JSON Schema output and streaming

🚀 Get Started

- OpenAI Responses-compatible endpoint — Use model gpt-6-3-astra on /codex/v1/responses
- Docs: <https://docs.kie.ai/market/chat/gpt-6-3-astra>
- Try it now: <https://kie.ai/gpt-6-3-astra>

Bring your hardest projects to GPT-6.3 Astra on KIE today. ✨

---

2026-12-11

General API

### 🚀 Nano Banana 3 Now Supports Upscale and Segment on KIE — Plus Video and Mask Editing

https://docs.kie.ai/market/google/nano-banana-3

Dear developers and creators,

Nano Banana 3 now supports two new endpoints and a set of new controls on KIE. 🖼️ Upscale images up to 8K, cut objects out as transparent PNGs, guide a generation with a video, and edit only the area you mark.

✨ What's New

- Upscale — The new nano-banana-3-upscale endpoint returns any PNG or JPEG at 2K, 4K or 8K with the same composition
- Segment — The new nano-banana-3-segment endpoint extracts up to 6 named or marked objects as transparent PNGs, in place or centered
- Video reference — Use a public YouTube link or an MP4, MOV or WebM file up to 100 MB
- Mask editing — Change only the white area of a black-and-white PNG mask
- Output format — Choose PNG, JPEG or WebP
- Layer controls — Set the aspect ratio, layer count or per-layer descriptions; every layer now comes back as a PNG

🚀 Get Started

- New endpoints — nano-banana-3-upscale and nano-banana-3-segment
- Video, mask and output format — nano-banana-3
- Layer controls — nano-banana-3-layer-decomposition
- Try it now: <https://kie.ai/nano-banana-3>

Update your integration today and do more with Nano Banana 3 on KIE. ✨

---

2026-12-09

General API

### 📢 Nano Banana 3 Now Available on KIE — 8K Images, Transparent Assets and Layers

https://docs.kie.ai/market/google/nano-banana-3

Dear developers and creators,

Nano Banana 3 has landed on KIE. 🖼️ Google's latest high-efficiency image model turns a text prompt into a finished image or edits your own reference images, with output up to 8K, transparent backgrounds and a dedicated layer decomposition endpoint.

Use it for product shots, posters, stickers, icons and layered design assets.

🌟 Key Features

- Text to image — Describe the scene and get one image per task
- Reference-based editing — Add up to 14 reference images, up to 50 MB each, to edit, restyle or combine them
- Up to 8K — Choose 1K, 2K, 4K or the new 8K tier, in auto or 14 fixed aspect ratios from 1:8 to 8:1
- Transparent backgrounds — Get a PNG with transparency for stickers and icons, or cut the subject out of a reference image
- Layer decomposition — Turn one image into a clean background plus one transparent PNG per element, each in its original position

🚀 Get Started

- Text to image and image editing — nano-banana-3
- Layer decomposition — nano-banana-3-layer-decomposition
- Try it now: <https://kie.ai/nano-banana-3>

Create, edit and take apart your visuals with Nano Banana 3 on KIE today. ✨

---

2026-12-07

General API

### 📢 HappyWan and HappyWan Prime Now Available on KIE — 45-Second Video With Native Audio

https://docs.kie.ai/market/happywan/video

Dear developers and creators,

HappyWan has landed on KIE in two tiers, HappyWan and HappyWan Prime. 🎬 Alibaba's new video model handles text to video, first and last frames, references, editing and extension in one request, and generates sound together with the picture.

Both tiers use the same request fields and share one model page; switch between them at the top. Output is 480P, 720P or 1080P, 2 to 45 seconds, or let the model choose the length.

🌟 Key Features

- Five workflows — Text to video, first or first and last frames, references, edit and extend
- Mixed references — Up to 50 images, 10 videos and 10 audio clips, called Image 1, Video 1 and Audio 1 in the prompt
- Edit and extend — Rework a clip with a text instruction or continue it; extend returns only the new segment
- Native audio — On by default, can be turned off
- Flexible framing — Adaptive, 21:9, 16:9, 4:3, 1:1, 3:4 or 9:16

🚀 Get Started

- Call happywan/video or happywan/video-prime on the unified task endpoint, with an optional callback URL
- Try it now: <https://kie.ai/happywan>

Tell longer stories, with sound, using HappyWan on KIE today. ✨

---

2026-12-07

General API

### 📢 LongCat Avatar 1.6 Now Available on KIE — Talking and Singing Videos from One Image and One Audio Clip

https://docs.kie.ai/market/longcat/avatar-1-6

Dear developers and creators,

LongCat Avatar 1.6 is now on KIE. 🎙️ Give it one image and one audio clip, and the person, cartoon or 3D character in the image speaks or sings along with your audio, with the audio kept as the soundtrack.

✨ Highlights

- One image and one audio clip in, a lip-synced video out
- Audio from 1 to 180 seconds; the video is as long as your audio
- 480p or 720p at 25 fps, following your image's aspect ratio
- Optional prompt to guide expression, head and hand movement and the camera
- Seed support for repeatable results
- Billed on the actual video length, to 0.01 s

🚀 Get Started

- Call longcat/avatar-1-6 on the unified task endpoint and add a callback URL to get notified
- Try it now: <https://kie.ai/longcat-avatar-1-6>

Bring a portrait to life with your own voice. ✨

---

2026-12-01

General API

### 📢 Eleven v4 and Eleven v4 Turbo Now Available on KIE — Emotive Voices, Real-Time Speed

https://docs.kie.ai/market/elevenlabs/text-to-speech-v4

Dear developers and creators,

Eleven v4 and Eleven v4 Turbo have landed on KIE. 🎙️ Eleven v4 is ElevenLabs' most emotive voice model yet, letting you direct emotion and delivery with audio tags right in your script. Eleven v4 Turbo brings v4 expressiveness at low latency, built for real-time apps and voice agents.

Both models take single-speaker text or multi-speaker dialogue, with 20 built-in voices, 90+ languages plus automatic detection, and up to 10,000 characters per request. Use them for narration, audiobooks, podcasts, game characters and voice assistants.

✨ Eleven v4

- Audio tags — Cues such as \[laughs\], \[whispers\] and \[sighs\] shape emotion line by line
- Multi-speaker dialogue — Give each segment its own voice and generate the whole conversation in one request
- Built-in audio effects — Phone or radio filters, background noise, room reverb, distance and stereo pan, alone or combined

✨ Eleven v4 Turbo

- Low latency — v4 expressiveness tuned for speed
- Real-time ready — A natural fit for live voice agents and interactive apps
- Same controls as v4 — Audio tags, text or dialogue, voices, stability, similarity, language and audio effects

🚀 Get Started

- Eleven v4: <https://kie.ai/elevenlabs-v4?model=elevenlabs%2Ftext-to-speech-v4>
- Eleven v4 Turbo: <https://kie.ai/elevenlabs-v4?model=elevenlabs%2Ftext-to-speech-v4-turbo>

Give your product a voice that truly performs, on KIE today. ✨

---

2026-12-01

General API

### 📢 Seed Audio 1.5 Now Available on KIE — Voices, Effects and Music in One Pass

https://docs.kie.ai/market/bytedance/seed-audio-1-5-text-to-audio

Dear developers and creators,

🎧 Seed Audio 1.5 from ByteDance is now available on KIE. Describe a scene once and get dialogue, sound effects, background music and ambience together in a single audio file, or bring your own video and voices.

🌟 Key Features

- Text to Audio — up to 6 minutes per request, with multi-speaker dialogue, sound effects and music, and timeline control in the prompt
- Reference voices — up to 6 reference audios to set who sounds like whom, or one reference image for the scene
- Video to Audio — a matching soundtrack with dialogue and effects for your video
- Video Dubbing — translate speech in Chinese or English videos into 30 languages
- Audio Separation — split a mix into dialogue, sound effects and music tracks
- MP3 or WAV output

🚀 Get Started

- Text to Audio: bytedance/seed-audio-1-5-text-to-audio
- Video to Audio: bytedance/seed-audio-1-5-video-to-audio
- Video Dubbing: bytedance/seed-audio-1-5-video-dubbing
- Audio Separation: bytedance/seed-audio-1-5-audio-separation
- Try it now: <https://kie.ai/seed-audio-1-5>

✨ Start building richer audio experiences with Seed Audio 1.5 on KIE today.

---

2026-11-26

General API

### 📢 Seedream 5.5 Now Supports 3K Output on KIE

https://docs.kie.ai/market/seedream/5-5-text-to-image

Dear developers and creators,

Seedream 5.5 on KIE now supports 3K output. 🖼️ Text-to-image and image-to-image requests can set size to 3K for sharper product details, crisper small text and larger campaign visuals, across the same 8 aspect ratios.

🌟 What's New

- 3K resolution — The highest tier, about 8.3 megapixels per image: 3840 × 2160 at 16:9 (4K UHD) or 2880 × 2880 at 1:1
- 8 aspect ratios — 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3 and 21:9
- Fixed ratio at 3K — Choose a fixed aspect ratio; auto stays available at 1K to 2K
- Layer decomposition — Unchanged, still 1K, 1.5K or 2K

🚀 Get Started

- Set size to 3K in seedream/5-5-text-to-image or seedream/5-5-image-to-image
- Try it now: <https://kie.ai/seedream-5-5>

Create sharper Seedream 5.5 visuals on KIE today. ✨

---

2026-11-26

General API

### 🚀 Seedance 2.5 Draft Now Supports Native 4K on KIE — Approve in 480p, Finish in 4K

https://docs.kie.ai/market/bytedance/seedance-2-5-draft

Dear developers and creators,

Seedance 2.5 Draft on KIE can now upgrade your drafts to native 4K. 🎬 Preview an idea as a quick 480p draft, and once it looks right, turn that draft into a final video generated directly at 4K instead of upscaled.

✨ What's New

- Native 4K finals — Upgrade a draft to 4K, generated at full resolution, not upscaled
- Built on your draft — The final reuses the draft's prompt, assets, seed, aspect ratio and duration
- 10-bit color — 4K finals come with smoother gradients and more room for grading
- Your choice — Pick 1080p or 4K for each upgrade; 1080p stays the default

🚀 Get Started

- Draft — Create a 480p draft with bytedance/seedance-2-5 and draft set to true
- Upgrade — Call bytedance/seedance-2-5-draft with your draft's task ID and resolution set to 4k
- Format — 4K video is encoded as H.265 (HEVC); make sure your player or pipeline supports it
- Try it now: <https://kie.ai/seedance-2-5>

Upgrade your best drafts to native 4K today. ✨

---

2026-11-23

General API

### 📢 KIE NSFW Moderation Now Available on KIE — Check Text and Images in One Request

https://docs.kie.ai/market/kie/nsfw-moderation

Dear developers and creators,

KIE NSFW Moderation has landed on KIE. 🔍 Send a prompt, an image, or both, and get a clear pass or block verdict before the content goes any further. Pick the scene that fits your platform: adult, social or strict.

🌟 Key Features

- Text, image or both — Check either one alone, or both together in a single joint review
- Three scenes — adult, social (default) or strict
- One field to act on — A pass or block verdict, plus the NSFW level and per-input details
- Broad input — Text up to 12,000 characters in any language; one JPG, PNG, WEBP or GIF (first frame) image up to 20 MB and 50 megapixels
- Other categories flagged — Violence, weapons and similar categories are listed for reference and do not affect the verdict
- Same rule in every scene — Detected sexual content involving minors is blocked, with a minor-risk score in each result

🚀 Get Started

- Send text, image_url or both, plus a scene; for video, check sampled frames one by one
- Try it now: <https://kie.ai/nsfw-moderation>

Add a moderation step to your workflow with KIE NSFW Moderation today. ✨

---

2026-11-20

General API

### 🚀 Kling 4.0 Now Supports 4K and HDR on KIE — Sharper Detail, Richer Color

https://docs.kie.ai/market/kling/v4-reference-to-video

Dear developers and creators,

Kling 4.0 on KIE now generates video in 4K and can output HDR. 🎬 Set resolution to 4k for more detail on large screens, and set dynamic_range to hdr for 10-bit HLG video at 1080p or 4K.

✨ What's New

- 4K output — A new resolution option alongside 720P and 1080P
- HDR output — 10-bit HLG video in HEVC, available at 1080P and 4K
- Both endpoints — Reference to Video and Keyframe to Video support 4K and HDR
- Same workflows — References, keyframes and native audio work as before

🚀 Get Started

- 4K — Set resolution to 4k on kling-4.0/reference-to-video or kling-4.0/keyframe-to-video
- HDR — Set dynamic_range to hdr together with resolution 1080p or 4k; the default is sdr
- Playback — HDR files use HEVC with HLG, which not every browser, player or transcoding pipeline supports; 4K and HDR also take longer to generate
- Try it now: <https://kie.ai/kling-4-0>

Bring 4K detail and HDR color to your next Kling 4.0 video on KIE today. ✨

---

2026-11-19

General API

### 📢 LTX 2.5 Fast and Pro Now Available on KIE — Video and Native Audio in One Pass

https://docs.kie.ai/market/ltx/2-5-fast-text-to-video

Dear developers and creators,

LTX 2.5 has landed on KIE in two tiers. 🎬 Lightricks' video model creates the picture and its sound together, with dialogue, sound effects and ambience in one pass, and quoted lines are spoken in their original language. Fast takes you from quick drafts to 20-second scenes; Pro adds a detail pass for sharper faces, textures and on-screen text.

✨ LTX 2.5 Fast

- Text to video, image to video and audio to video
- 6 to 20 seconds at 720p, 1080p or 1440p, 24 to 50 fps (10 seconds max at 1440p or 48/50 fps)
- Multi-shot prompts, plus lip-synced talking, singing or beat-driven motion from your own audio

✨ LTX 2.5 Pro

- Text to video and image to video
- Sharper faces, skin, fabric and metal textures, and clearer on-screen text
- 6, 8 or 10 seconds at 720p or 1080p, 24 to 50 fps

🚀 Get Started

- Call all five models on the unified task endpoint and add a callback URL to get notified
- Try it now: <https://kie.ai/ltx-2-5>

Choose Fast for speed and length, Pro for the finest detail. ✨

---

2026-11-19

General API

### 📢 Gemini 4 Neon Now Available on KIE — 1M Context for High-Frequency Complex Work

https://docs.kie.ai/market/gemini/gemini-4-neon

Dear developers and creators,

Gemini 4 Neon has landed on KIE. 💬 It sits between Gemini 4 Hydrogen and Gemini 4 Carbon, built for high-frequency complex work such as coding, analysis and research, with a thinking level you can set from low to extra high.

It reads text, images, video, audio and PDF, and is available on both the native Gemini endpoint and the OpenAI-compatible endpoint.

🌟 Key Features

- 1M-token context — 1,048,576 tokens shared across input, thinking and output
- Multimodal input — Text, images, video, audio and PDF, up to 10 files per message
- Four thinking levels — Low, medium, high (default) and extra high, with optional thought output
- Google Search grounding — Real-time information retrieval via Google Search
- Streaming — Supported on both endpoints

🚀 Get Started

- Native Gemini — Call streamGenerateContent
- OpenAI-compatible — Call chat completions and send all media in one unified format
- Try it now: <https://kie.ai/gemini-4-neon>

Bring your everyday coding, analysis and research workloads to Gemini 4 Neon on KIE today. ✨

---

2026-11-19

General API

### 🚀 Seedance 2.5 Now Supports Native 4K on KIE — Ultra HD With 10-Bit Color

https://docs.kie.ai/market/bytedance/seedance-2-5

Dear developers and creators,

Seedance 2.5 now supports native 4K on KIE. 🎬 Set the resolution to 4k and the model generates the video directly at 4K (3840×2160 at 16:9) instead of upscaling a lower-resolution result, so every frame holds up on large screens and in post-production.

✨ What's New

- Native 4K — Generated at full resolution, not upscaled
- 10-bit color — Smoother gradients and more room for grading
- Same workflows — Text-to-video, image-to-video and multimodal references all run at 4K
- More choice — Pick 480p, 720p, 1080p or 4K per request

🚀 Get Started

- Resolution — Set resolution to 4k on bytedance/seedance-2-5
- Format — 4K video is encoded as H.265 (HEVC); make sure your player or pipeline supports it
- Try it now: <https://kie.ai/seedance-2-5>

Update your integration today and deliver Seedance 2.5 video in native 4K. ✨

---

2026-11-18

General API

### 📢 Kling Image 4.0 Now Available on KIE — Native 8K Images, Sets and Long Pages

https://docs.kie.ai/market/kling-4-0/image

Dear developers and creators,

Kling Image 4.0 has landed on KIE. 🖼️ Kling AI's new image model creates sharp, realistic visuals in native 2K, 4K or 8K, and handles in-image text and full-page layouts.

Two models are live: Kling 4.0 Image for single images and coherent image sets, and Kling 4.0 Long Image for scrolling webpage designs and e-commerce product detail pages.

🌟 Key Features

- Up to 8K output — 2K, 4K or 8K, in auto or 8 aspect ratios from 21:9 to 9:16
- References and elements — Up to 10 reference images, plus elements built from 2–4 views of one subject
- Image sets — Series mode creates a coherent set of 2 to 10 images; default mode returns 1 to 9
- E-commerce detail pages — Turn 1–3 product photos into a short, medium or long detail page at 1K or 2K
- Webpage designs — Generate a full webpage design, with an optional style image and subject image
- Text in the picture — Put the words you want rendered in quotation marks

🚀 Get Started

- Single images and sets — kling-4-0/image
- Long images — kling-4-0/long-image
- Try it now: <https://kie.ai/kling-image-4-0>

Design your next campaign or product page with Kling Image 4.0 on KIE today. ✨

---

2026-11-18

General API

### 📢 GPT-6.2 Sol and GPT-6.2 Astra Now Available on KIE — Everyday Work to Frontier Projects

https://docs.kie.ai/market/chat/gpt-6-2-sol

Dear developers and creators,

GPT-6.2 Sol and GPT-6.2 Astra have landed on KIE. 💬 OpenAI positions Sol as its efficient, versatile model for everyday work and multistep agentic workflows, and Astra as its frontier model for the hardest projects. Both run on an OpenAI Responses-compatible endpoint, so you can match the right model to every job.

✨ GPT-6.2 Sol

- Everyday work — Coding, writing and multistep agent workflows, with strong results from fewer output tokens, per OpenAI
- Long-context work — Built for large codebases and long documents, per OpenAI

✨ GPT-6.2 Astra

- Frontier work — Built by OpenAI for demanding engineering, science and professional tasks
- Better builds — Cleaner code, better frontends and 3D models, per OpenAI

🌟 Both Models

- Flexible input — Text, images (URL or base64) and files in one message
- Reasoning control — low, medium (default), high, xhigh or max effort
- Tools and structure — Web search or function calling (one per request), JSON Schema output and streaming

🚀 Get Started

- OpenAI Responses-compatible endpoint — Use model gpt-6-2-sol or gpt-6-2-astra on /codex/v1/responses
- Try GPT-6.2 Sol: <https://kie.ai/gpt-6-2-sol>
- Try GPT-6.2 Astra: <https://kie.ai/gpt-6-2-astra>

Pick your GPT-6.2 model and start building on KIE today. ✨

---

2026-11-16

General API

### 📢 Seedance 2.5 Flash Now Available on KIE — Up to 30 Seconds in 720p With Native Audio

https://docs.kie.ai/market/bytedance/seedance-2-5-flash

Dear developers and creators,

Seedance 2.5 Flash has landed on KIE. 🎬 The Flash tier of ByteDance's Seedance 2.5 uses the same request fields and generates 4 to 30 seconds of 480p or 720p video with synchronized audio, from text, a first frame, first and last frames, or multimodal references.

It also accepts a prompt with only an audio reference, so a music track and a scene description are enough to start. It suits social clips, ad concepts, music-led visuals and high-volume iteration.

🌟 Key Features

- Flexible length — 4 to 30 seconds, or -1 to let the model choose
- Multimodal references — Up to 10 images, 5 videos and 5 audio clips per request
- Audio-only reference — A prompt plus reference audio, no image or video needed
- Frame control — Start from a first frame, or set both first and last frames
- Synchronized audio — Generated together with the video, on by default
- Video editing — Rework a reference video with a text instruction

🚀 Get Started

- Call bytedance/seedance-2-5-flash through the KIE API; the mode follows your inputs
- Try it now: <https://kie.ai/seedance-2-5-flash>

Turn your next prompt, image or soundtrack into video with Seedance 2.5 Flash on KIE today. ✨

---

2026-11-13

General API

### 📢 Gemini 4 Hydrogen Now Available on KIE — Multimodal Chat With Four Thinking Levels

https://docs.kie.ai/market/gemini/gemini-4-hydrogen

Dear developers and creators,

Gemini 4 Hydrogen has landed on KIE. 💬 It brings multimodal chat across text, images, video, audio and PDF, with a thinking level you can set from low to extra high.

It is available on both the native Gemini endpoint and the OpenAI-compatible endpoint, with Google Search grounding and streaming on each.

🌟 Key Features

- Multimodal input — Text, images, video, audio and PDF, up to 10 files per message
- Four thinking levels — Low, medium, high and extra high, with optional thought output
- Google Search grounding — Real-time information retrieval via Google Search
- Streaming — Server-sent events on both endpoints

🚀 Get Started

- Native Gemini — Call streamGenerateContent
- OpenAI-compatible — Call chat completions and send all media in one unified format
- Try it now: <https://kie.ai/gemini-4-hydrogen>

Start building multimodal chat with Gemini 4 Hydrogen on KIE today. ✨

---

2026-11-12

General API

### 🚀 Gemini Omni 1.2 Flash Now Supports Extend and Characters on KIE — Keep the Story Going

https://docs.kie.ai/market/google/gemini-omni-flash-1-2-extend

Dear developers and creators,

Gemini Omni 1.2 Flash on KIE can now extend finished clips and reuse the same characters across shots, so one idea can grow into a longer story. 🎬

✨ What's New

- Extend — Add 3 to 10 seconds to a finished 360P or 720P Gemini Omni 1.2 Flash video of up to 15 seconds
- Full clip returned — The original plus the new part as one video, at the source resolution
- Chain extensions — Extend an extended clip again while the source stays within 15 seconds
- Reference images — Up to 3 images keep subjects consistent in the new part
- Billed on new seconds — Only the added seconds are charged
- Characters — Create one from a portrait and a description, then use up to 2 per generation, on top of the 6 reference images (not with first and last frames)

🚀 Get Started

- Extend — Call google/gemini-omni-flash-1-2-extend with the source task_id, a prompt and duration
- Characters — Create one with /api/v1/omni/character/create, then pass the characterId in character_ids
- Try it now: <https://kie.ai/gemini-omni-1-2-flash>

Turn single shots into longer stories with a consistent cast on KIE today. ✨

---

2026-11-11

General API

### 🚀 Suno API: Speech — Expressive Voiceovers With Optional Background Music

https://docs.kie.ai/suno-api/generate-speech

Dear developers and creators,

Suno Speech is now available through the Suno API on KIE. 🎙️ Suno's newest audio model turns text into expressive speech with natural tone, rhythm and emotion, and can lay an original score underneath in the same track.

Made for voiceovers, podcasts, audiobooks, ads and short-video dubbing.

✨ What's New

- Simple mode — Describe the scene in one line and the model writes and performs the script
- Advanced mode — Bring your own script of up to 5,000 characters
- Tone direction — Describe tone, pacing, emotion, accent and setting in up to 1,000 characters
- Voice and variety — Choose a female or male voice, and set variety from 0 (exact style) to 4 (unreasonably varied)
- Background music — Turn an original score on or off
- Two takes per request — Each task returns two audio clips

🚀 Get Started

- Endpoint — Generate Speech (ai-music-api/speech): set customMode to false with a prompt, or true with a script and optional tone, variety, vocalGender and backgroundMusic
- Results arrive through callBackUrl, or poll recordInfo
- Docs: <https://docs.kie.ai/suno-api/generate-speech>
- Try it now: <https://kie.ai/suno-api?model=ai-music-api%2Fspeech>

Give your next project a voice with Suno Speech today. ✨

---

2026-11-11

General API

### 📢 Gemini 4 Carbon Now Available on KIE — Deepest Reasoning for Code, Research and Analysis

https://docs.kie.ai/market/gemini/gemini-4-carbon

Dear developers and creators,

Gemini 4 Carbon has landed on KIE. 💬 Google's deepest-reasoning model, built on Gemini 4 Argon, is made for hard problems in software engineering, multimodal knowledge work and scientific reasoning. It spends more thinking per turn to explore hypotheses and verify its work before it answers.

It reads text, images, video, audio and PDF, and is available on both the native Gemini endpoint and the OpenAI-compatible endpoint.

🌟 Key Features

- Multimodal input — Text, images, video, audio and PDF
- Three thinking levels — Low, medium (default) and high, with optional thought output
- Google Search grounding — Answers backed by live web results
- Streaming — Supported on both endpoints

🚀 Get Started

- Native Gemini — Call streamGenerateContent
- OpenAI-compatible — Call chat completions from your existing OpenAI-style code
- Try it now: <https://kie.ai/gemini-4-carbon>

Bring your hardest debugging, research and analysis tasks to Gemini 4 Carbon on KIE today. ✨

---

2026-11-11

General API

### 📢 MiniMax H3 Image Now Available on KIE — Native 4K Output and Multi-Reference Edits

https://docs.kie.ai/market/minimax-h3/text-to-image

Dear developers and creators,

MiniMax H3 Image has landed on KIE. 🖼️ MiniMax's new image model handles both text-to-image and image editing, generating images of up to about 16 megapixels directly, with sharp detail and readable text inside the picture.

Two endpoints cover generation from a prompt and editing with up to 16 reference images, at 1K, 2K or 4K, ready for posters, banners, product shots and campaign visuals.

🌟 Key Features

- Up to 4K output — 1K, 2K or 4K (about 16 MP) in 10 aspect ratios, plus auto
- Custom sizes — Set an exact width and height, from 0.66 MP up to 20 MP
- Multi-reference editing — Combine up to 16 reference images and refer to them by upload order in the prompt
- Prompt expansion — On by default; keep it on for better image quality
- Bilingual prompts — Chinese or English prompts up to 5,000 characters, PNG or JPEG output, optional seed

🚀 Get Started

- Generate from text — minimax-h3/text-to-image
- Edit with references — minimax-h3/image-edit
- Try it now: <https://kie.ai/minimax-h3-image>

Create large-format, detail-rich visuals with MiniMax H3 Image on KIE today. ✨

---

2026-11-11

General API

### 📢 KIE Image Upscale Now Available — 1x to 8x With Text That Stays True

https://docs.kie.ai/market/kie/image-upscale

Dear developers and creators,

KIE Image Upscale has landed on KIE. 🖼️ Our KIE hosted image upscaler turns low-resolution photos, AI-generated images and design assets into sharp 2K, 4K or 8K results, restoring detail generatively while a fidelity pass keeps text exactly as written — never rewritten.

Send one image URL, pick an upscale factor and get the same image back, only sharper. 1x enhances quality at the original size.

🌟 Key Features

- Four upscale factors — 1x, 2x (default), 4x or 8x, exact integer multiples, no cropping
- Text stays true — A fidelity pass upscales text regions without rewriting lettering
- Generative detail — Texture and edges are restored, not simply stretched
- Simple input — Any public image URL up to 20 MB: JPG, PNG, WEBP or GIF (first frame)
- Predictable output — Up to 67 MP (about 8192×8192); format follows the input: JPG → JPG, WEBP → WEBP, everything else → PNG; result links valid for 14 days

🚀 Get Started

- Call kie/image-upscale on the unified task endpoint with your image URL and upscale_factor; add a callback URL to get notified
- Try it now: <https://kie.ai/image-upscaler>

Give every image a sharper finish with KIE Image Upscale today. ✨

---

2026-11-10

General API

### 📢 Seedream 5.5 Now Available on KIE — Multi-Turn Edits and Native Transparent Assets

https://docs.kie.ai/market/seedream/5-5-text-to-image

Dear developers and creators,

Seedream 5.5 has landed on KIE. 🖼️ ByteDance Seed's newest image model brings more creativity and more precise execution: edit the same image round after round while unedited regions stay intact at the pixel level, create assets with transparent or semi-transparent backgrounds in one step, and get more natural lighting, finer materials and more refined skin textures.

Three endpoints cover text-to-image, image-to-image and layer decomposition at 1K, 1.5K or 2K, ready for product shots, marketing visuals, stickers and design assets that need clean, repeatable edits.

🌟 Key Features

- Multi-turn editing — Targeted changes that leave everything else untouched
- Native transparency — Set the background to transparent for PNG cut-outs
- Multi-reference editing — Up to 10 input images per image-to-image request
- Flexible output — 1K, 1.5K or 2K in 8 aspect ratios, PNG or JPEG
- Layer decomposition — A base image plus up to 99 layers, with optional text recognition

🚀 Get Started

- Generate or edit — seedream/5-5-text-to-image or seedream/5-5-image-to-image
- Split into layers — seedream/5-5-layer-decomposition
- Try it now: <https://kie.ai/seedream-5-5>

Create cleaner, editable visuals with Seedream 5.5 on KIE today. ✨

---

2026-11-10

General API

### 📢 KIE Video Upscale Now Available — Upscale Any Clip to 1080P, 2K or 4K

https://docs.kie.ai/market/kie/video-upscale

Dear developers and creators,

KIE Video Upscale has landed on KIE. 🎬 Our KIE hosted upscaler turns low-resolution clips, AI-generated shots and 480p or 720p social footage into sharp 1080P, 2K or 4K video, restoring texture and edge detail instead of simply stretching pixels.

Send one video URL, pick the output resolution and get the same clip back, only sharper.

🌟 Key Features

- Three output tiers — 1080P, 2K (default) or 4K, set with a single resolution parameter
- Faithful to the source — Original frame rate, frame count and aspect ratio, no cropping
- Audio kept — Clips with a soundtrack return with their sound
- Simple input — Any public video URL up to 50 MB and 60 seconds, in MP4, MOV or MKV format
- Ready-to-use output — MP4 (H.264 + AAC); result links stay valid for 14 days

🚀 Get Started

- Call video/upscale on the unified task endpoint with your video URL and target resolution; add a callback URL to get notified
- Try it now: <https://kie.ai/video-upscaler>

Give every clip a sharper finish with KIE Video Upscale today. ✨

---

2026-11-09

General API

### 📢 Gemini Omni 1.2 Flash Now Available on KIE — 15-Second Clips With Native Audio

https://docs.kie.ai/market/google/gemini-omni-flash-1-2

Dear developers and creators,

Gemini Omni 1.2 Flash has landed on KIE. 🎬 Google's updated Omni model generates and edits video with native, synchronized audio, and now lets you set the clip length anywhere from 3 to 15 seconds.

One model covers text-to-video, reference images, first and last frames and video editing, so you can draft, direct and revise a shot without switching tools.

🌟 Key Features

- Flexible duration — 3 to 15 seconds per clip
- Native audio — Dialogue, music and sound effects generated with the picture
- Reference images — Up to 6 images to keep characters, products and scenes consistent
- First and last frames — Set how a shot opens and ends, 3 to 10 seconds
- Video editing — Change a clip of up to 15 seconds with a text instruction
- Resolutions — 360P, 720P, 1080P and 4K, in 16:9 or 9:16

🚀 Get Started

- Call google/gemini-omni-flash-1-2 through the KIE API; the mode follows the inputs you send
- Try it now: <https://kie.ai/gemini-omni-1-2-flash>

Create and edit your next 15-second story with Gemini Omni 1.2 Flash on KIE today. ✨

---

2026-11-05

General API

### 📢 GPT Image 2.6 Now Available on KIE — Faster Flare and Sharper Sunburst

https://docs.kie.ai/market/gpt/gpt-image-2-6-flare-text-to-image

Dear developers and creators,

GPT Image 2.6 has landed on KIE. 🖼️ OpenAI's newest image models come in two flavors: GPT-Image-2.6 Flare for fast iteration, with better layouts for posters and product shots, and GPT-Image-2.6 Sunburst for detailed work with stronger consistency across edits. OpenAI reports generation about 50% faster than before.

Need high volume on a budget? Try GPT Image 2.6 (Economy): same GPT Image 2.6 model, served through our economy channel on a simpler per-image plan, 1K only.

🌟 Key Features

- Text-to-image and image-to-image — On Flare, Sunburst and Economy
- Up to 4K — Flare and Sunburst output at 1K, 2K or 4K, with auto plus 15 aspect ratios
- Multi-reference editing — Up to 16 input images in a single edit request
- Animated GIFs — Text-to-image GIF output with frame count and frame duration control
- Transparent backgrounds — Clean cut-outs, icons and stickers at 1K

🚀 Get Started

- Flare — gpt-image-2-6/flare-text-to-image or gpt-image-2-6/flare-image-to-image
- Sunburst — gpt-image-2-6/sunburst-text-to-image or gpt-image-2-6/sunburst-image-to-image
- Economy — gpt-image-2-6/economy-text-to-image or gpt-image-2-6/economy-image-to-image
- Try it now: <https://kie.ai/gpt-image-2-6>

Pick Flare for speed, Sunburst when every detail counts, and Economy for volume. ✨

---

2026-11-05

General API

### 📢 Kling 4.0 Flash Now Available on KIE — Fast 720p Video From References and Keyframes

https://docs.kie.ai/market/kling/v4-flash-reference-to-video

Dear developers and creators,

Kling 4.0 Flash has landed on KIE. 🎬 Kling AI's speed-focused member of the 4.0 generation is built for high-volume creative work: the same 4.0 visual language, tuned for faster turnaround.

Two endpoints are live in 720p, from 3 to 20 seconds per clip: Reference to Video, which turns text, images, videos and elements into one clip, and Keyframe to Video, which animates a first frame or runs as plain text-to-video without one.

🌟 Key Features

- 3–20 second clips — Pick the exact duration your cut needs, in 720p
- Omni Reference — Up to 10 images, 5 videos and 7 elements per request, mentioned as @image*1, @video*1 or @name
- Sound — Give an element a voice with voice_url, or keep the original sound of reference videos
- First-frame control — Start from your own image, or leave it out for text-to-video
- Aspect ratios — 16:9, 9:16, 1:1 and 21:9, plus auto for Reference to Video

🚀 Get Started

- Reference to Video — kling-4.0/flash-reference-to-video
- Keyframe to Video — kling-4.0/flash-keyframe-to-video
- Try it now: <https://kie.ai/kling-4-0-flash>

Iterate faster with Kling 4.0 Flash on KIE today. ✨

---

2026-11-05

General API

### 📢 Kimi K3.1 Pro Now Available on KIE — 1M Context, Reasoning and Tools

https://docs.kie.ai/market/kimi/kimi-k3-1-pro

Dear developers and creators,

Kimi K3.1 Pro has landed on KIE. 💬 Moonshot AI's newest flagship is post-trained from Kimi K3 for coding, 3D creation, financial research and factual accuracy, with a 1M-token context window that keeps whole codebases and long documents in view.

It is exposed through the same OpenAI Responses-compatible endpoint as Kimi K3, so existing chat integrations move over by changing the model name.

🌟 Key Features

- 1M-token context — Work across large repositories, long reports and multi-document tasks without chunking
- Reasoning on by default — Set reasoning.effort to low, high or max
- Function calling — Custom tools, with optional JSON-constrained answers
- Image input — Send images alongside text in the same request
- Streaming — Token-by-token output for responsive apps

🚀 Get Started

- Endpoint — POST /openai/v1/responses with model set to kimi-k3-1-pro
- Migrating from Kimi K3 — Keep your request body, swap the model name
- Chat requests only for now — Agent frameworks are not supported yet
- Try it now: <https://kie.ai/kimi-k3-1-pro>

Put Kimi K3.1 Pro to work on your hardest coding and reasoning tasks today. ✨

---

2026-11-05

General API

### 📢 Nemotron 3.5 Transcribe Now Available on KIE — 40 Languages, Timestamps and Speakers

https://docs.kie.ai/market/nvidia/nemotron-3-5-transcribe

Dear developers and creators,

Nemotron 3.5 Transcribe has landed on KIE. 🎙️ NVIDIA's new speech-to-text model turns recordings into clean, punctuated transcripts in 40 languages and detects the language automatically. On the public Open ASR English benchmarks it averages 4.71% word error rate, ahead of Whisper-large-v3.

Send an audio URL, or a video with an audio track, up to 60 minutes long. Choose a plain transcript, a transcript with word timestamps and speaker labels, or a translation to or from English.

🌟 Key Features

- 40 languages — Automatic language detection, no language setting needed
- Timestamps and speakers — Word-level timing and speaker labels in the same request
- Speech translation — Translate speech to or from English in one call
- Long recordings — Up to 60 minutes and 200 MB per file, audio or video

🚀 Get Started

- Submit an audio URL — Receive the transcript plus a full JSON result with words and speakers
- Try it now: <https://kie.ai/nemotron-3-5-transcribe>

Bring accurate, multilingual transcription to your product with Nemotron 3.5 Transcribe on KIE. ✨

---

2026-10-27

General API

### 📢 GPT-6.1 Terra Now Available on KIE — Fast, Efficient Visual Reasoning and Writing

https://docs.kie.ai/market/chat/gpt-6-1-terra

Dear developers and creators,

GPT-6.1 Terra has landed on KIE. 💬 OpenAI describes it as a fast, efficient model that combines detailed visual reasoning and precise computer use with clearer, more natural writing — a significant step up from GPT-5.6 Terra. It runs on an OpenAI Responses-compatible endpoint, with a 1,050,000-token context window as listed on the model page.

🌟 Key Features

- Visual reasoning — Interpret technical drawings, match product photos to catalog entries and read application screens
- Huge context — 1,050,000 tokens as listed on the model page; an 898,828-token input completed normally in our tests on KIE
- Flexible input — Text, images and files in a single message
- Reasoning control — none, low, medium (default), high, xhigh or max effort
- Tools — Web search or function calling (one per request)

🚀 Get Started

- OpenAI Responses-compatible endpoint — Use model gpt-6-1-terra on /codex/v1/responses
- Docs: <https://docs.kie.ai/market/chat/gpt-6-1-terra>
- Try it now: <https://kie.ai/gpt-6-1-terra>

Get fast, clear results on everyday visual and writing work with GPT-6.1 Terra on KIE today. ✨

---

2026-10-23

General API

### 📢 OmniHuman 2.0 Now Available on KIE — Full-Body Performance From One Photo

https://docs.kie.ai/market/omnihuman-2-0

Dear developers and creators,

OmniHuman 2.0 has landed on KIE. 🎭 ByteDance's new avatar model turns one image and one audio clip into a full performance: expressive faces, natural gestures and camera moves that follow the rhythm and emotion of the speech or song.

Where OmniHuman 1.5 focused on lip-sync, 2.0 adds film-grade body motion, multi-person scenes and text-prompt direction, so a single portrait can carry a talk, a song or a dialogue.

🌟 Key Features

- Image + audio to video — One portrait and a voice or music track, up to 300 seconds
- Full-body performance — Gestures, posture and expressions driven by the audio's rhythm and emotion
- Multi-person scenes — Several characters in one frame, each performing to the track
- Prompt direction — Optional text to steer actions, camera movement and scene details
- Broad subjects — Real people as well as anime and cartoon characters, in portrait, square or landscape
- Native 720P output

🚀 Get Started

- Submit one image, one audio file and an optional prompt to omnihuman-2-0
- Try it now: <https://kie.ai/omnihuman-2-0>

Give your characters a voice and a stage with OmniHuman 2.0 on KIE today. ✨

---

2026-10-23

General API

### 📢 PixVerse V6 Max Now Available on KIE — Cinematic 15-Second 1080P With Audio

https://docs.kie.ai/market/pixverse/v6-max-text-to-video

Dear developers and creators,

PixVerse V6 Max has landed on KIE. 🎬 The top model in PixVerse's V series is built for film, short drama, ad and music-video work: tighter prompt following, more realistic skin, fabric and lighting, and characters and products that stay consistent from shot to shot.

Write a full storyboard and V6 Max will follow it, with dialogue that lands on the right speaker and motion that keeps time with the music.

🌟 Key Features

- Text-to-Video and Image-to-Video — 1 to 15 seconds at 360P, 540P, 720P or 1080P
- Storyboard prompts — Up to 5,000 characters, enough for a full shot list
- Synchronized audio — Background music, sound effects and multi-character dialogue with lip-sync
- Consistency — Characters, products, packaging and on-screen text hold across close-ups and angle changes
- Aspect ratios — 16:9, 4:3, 1:1, 3:4, 9:16, 2:3, 3:2 and 21:9 for text-to-video; image-to-video follows the source image
- Seed — Set it to get repeatable results

🚀 Get Started

- Text to Video — pixverse-v6-max/text-to-video
- Image to Video — pixverse-v6-max/image-to-video
- Try it now: <https://kie.ai/pixverse-v6-max>

Shoot your next 15-second scene with PixVerse V6 Max on KIE today. ✨

---

2026-10-22

General API

### 📢 Kling 4.0 Now Available on KIE — 30-Second Stories With Omni Reference

https://docs.kie.ai/market/kling/v4-reference-to-video

Dear developers and creators,

Kling 4.0 has landed on KIE. 🎬 Kuaishou's new video model generates up to 30 seconds in one run, with stable high-speed motion, native audio and accurate lip-sync.

Two endpoints are live: Reference to Video, which turns text, images, videos, subjects and voices into one clip, and Keyframe to Video, which pins the frames the story must pass through.

🌟 Key Features

- Native 30-second generation — 3 to 30 seconds in one pass, at 720P or 1080P
- Omni Reference — Up to 10 images, 5 videos, 7 subjects and 3 voices per request, 15 in total, mentioned as @image*1, @video*1 or @name
- Video recreation — Reuse a reference video's camera moves and pacing while swapping characters or products
- Keyframe control — First frame, last frame and up to 8 middle frames
- Audio built in — Native audio with lip-sync, dialogue in 10+ languages
- Aspect ratios — auto, 16:9, 9:16, 1:1 and 21:9

🚀 Get Started

- Reference to Video — kling-4.0/reference-to-video; works as text-to-video without materials
- Keyframe to Video — kling-4.0/keyframe-to-video
- Try it now: <https://kie.ai/kling-4-0>

Direct your next 30-second story with Kling 4.0 on KIE today. ✨

---

2026-10-22

General API

### 🚀 Grok Imagine Video 1.5 Now Supports Keyframes on KIE — Pin First, Last and Mid Frames

https://docs.kie.ai/market/grok-imagine/1-5-preview

Dear developers and creators,

Grok Imagine Video 1.5 Preview now supports first, last and mid-video keyframes on KIE. ⚡ Pin the opening shot, the closing shot and up to four frames in between at timestamps you choose; the model generates the motion that connects them. Add a prompt to steer the action, or let the frames drive the clip.

A few stills become a storyboard you control: product reveals, before-and-after transitions, time-lapses and seamless loops, all with native audio.

✨ What's New

- First and last frame — first*frame*url and last*frame*url pin the opening and closing frames; use either or both
- Mid-video keyframes — keyframes takes up to 4 images, each with a url and a timestamp_s
- Seamless loops — loop_url uses one image as both start and end
- Flexible setup — Combine pinned frames with image_urls, at any duration from 1 to 15 seconds

🚀 Get Started

- Pass the new fields inside input when you call createTask
- Keyframe rules — timestamp_s must be greater than 0 and less than duration, at least 1/3 second apart
- Try it now: <https://kie.ai/grok-imagine-video-1.5>

Storyboard your next clip frame by frame with Grok Imagine Video 1.5 on KIE. ✨

---

2026-10-19

General API

### 📢 FLUX 3 Klein Now Available on KIE — Text-to-Image and Multi-Reference Editing up to 4K

https://docs.kie.ai/market/flux3/klein-text-to-image

Dear developers and creators,

FLUX 3 Klein has landed on KIE. 🖼️ Black Forest Labs' lightweight FLUX 3 image model turns a prompt into a polished image, or follows plain-language instructions to edit and combine up to 10 reference images in a single request.

With two endpoints, output up to 4K and nine aspect ratios, it suits product shots, posters with readable text and social visuals.

🌟 Key Features

- Text to image and image editing — Two models: flux-3/klein-text-to-image and flux-3/klein-edit-image
- Multi-reference editing — 1 to 10 reference images, referred to in the prompt as image 1, image 2, …
- Up to 4K — 1K, 2K or 4K output, nine aspect ratios from 21:9 to 9:21, auto ratio for edits
- Built-in prompt enhancement — Expands short prompts into fuller descriptions, on by default and easy to switch off
- Batch and reproducible — Up to 4 images per request, fixed seeds, PNG, JPEG or WebP output

🚀 Get Started

- Text to Image — Generate from a prompt through the unified createTask endpoint
- Image Editing — Upload reference images and describe what to change and what to keep
- Try it now in the playground and plug it into your pipeline in minutes: <https://kie.ai/flux-3>

Start creating with FLUX 3 Klein on KIE today. ✨

---

2026-10-17

General API

### 🚀 Suno API: Cover Any Song You've Generated — No Re-Upload Needed

https://docs.kie.ai/suno-api/upload-and-cover-audio

Dear developers and creators,

Suno Upload & Cover Audio now covers songs you have already generated on KIE. 🎵 Pass the original track's task*id and audio*id and get a fresh take in a new style, with the core melody kept intact. No downloading, no re-uploading.

The endpoint stays the same, so existing cover integrations keep working while you add the new input.

✨ What's New

- Cover by ID — Send task*id plus audio*id of a generated track instead of upload_url
- Pick the exact track — audio_id is the id of a specific track in the generation result (each track in the callback data or recordInfo carries its own id)
- Same controls — style, lyrics, title, instrumental, persona and the other parameters work as before
- Same delivery — Results arrive through callBackUrl, or poll recordInfo

🚀 Get Started

- Endpoint — Upload & Cover Audio (ai-music-api/upload-and-cover-audio): pass task*id and audio*id; upload_url is still the way to cover your own audio file
- Docs: <https://docs.kie.ai/suno-api/upload-and-cover-audio>
- Try it now: <https://kie.ai/suno-api?model=ai-music-api%2Fupload-and-cover-audio>

Update your integration today and remix your own catalogue in one call. ✨

---

2026-10-15

General API

### 🚀 Suno API: Convert Stems to WAV — Studio-Quality Files for Every Separated Track

https://docs.kie.ai/suno-api/convert-to-wav

Dear developers and creators,

Suno Convert to WAV now supports stems from Separate Vocals on KIE. 🎵 Split a track into vocals, instrumental or individual instruments, then turn any of those stems into a WAV file the same way you already convert full songs. Remixing, mastering and post-production can now run on lossless audio from the first split to the final mix.

✨ What's New

- Stems to WAV — Any stem returned by Separate Vocals, from vocals and instrumental to individual instruments, can be converted to WAV
- Same parameters — Pass the stem's task*id and audio*id to Convert to WAV; no new endpoint to integrate
- Callback included — The WAV download link arrives through the usual conversion callback

🚀 Get Started

- Step 1 — Run Separate Vocals and note the task*id and audio*id of the stem you want
- Step 2 — Call Convert to WAV with that task*id and audio*id
- Convert to WAV docs: <https://docs.kie.ai/suno-api/convert-to-wav>
- Separate Vocals docs: <https://docs.kie.ai/suno-api/separate-vocals>
- Try it now: <https://kie.ai/suno-api?model=ai-music-api%2Fseparate-vocals>

Update your integration today and take every stem to lossless. ✨

---

2026-10-14

General API

### 📢 Gemini 4 Argon Now Available on KIE — Frontier Reasoning for Code and Agents

https://docs.kie.ai/market/gemini/gemini-4-argon

Dear developers and creators,

Gemini 4 Argon has landed on KIE. 💬 Google DeepMind's frontier model is built for coding, long-document work and agents, holding a 1M-token context shared across input, reasoning and output so large codebases and long documents fit in a single call.

It reads text, images, video, audio and PDF, and is available on both the native Gemini endpoint and the OpenAI-compatible endpoint, ready for coding assistants, document analysis and agent workflows.

🌟 Key Features

- 1M-token context — Shared across input, reasoning and output
- Multimodal input — Text, images, video, audio and PDF
- Adjustable thinking — Low or high thinking level, with optional thought output
- Grounding and tools — Google Search grounding and function calling
- Streaming — Supported on both endpoints

🚀 Get Started

- Native Gemini — Call streamGenerateContent
- OpenAI-compatible — Call chat completions from your existing OpenAI-style code
- Try it now: <https://kie.ai/gemini-4-argon>

Put Gemini 4 Argon to work on your hardest tasks on KIE today. ✨

---

2026-10-12

General API

### 📢 Vidu Q4 Now Available on KIE — Cinematic Video with Synced Sound

https://docs.kie.ai/market/vidu-q4/image-to-video

Dear developers and creators,

Vidu Q4 has landed on KIE. 🎬 ShengShu Technology's latest video model turns a single image or a few references into cinematic, character-driven scenes: natural performances, coordinated camera work and dialogue with perfectly synced sound, all in one generation. No separate dubbing, no stitching.

With Image-to-Video and Reference-to-Video, output up to 4K and clips up to 16 seconds, it is built for short films, ads, character animation, music videos and social content that needs to look and sound professional.

🌟 Key Features

- Expressive characters — Natural facial expressions, gestures and emotional reactions in character scenes
- Consistent casts and scenes — Up to 15 reference images keep characters, outfits and settings consistent across shots
- Audio in the same pass — Dialogue and sound effects are generated together with the video, in sync
- Cinematic motion — Coordinated camera movement, smooth action, detailed lighting and effects

🚀 Get Started

- Image-to-Video — Animate a starting image
- Reference-to-Video — Guide generation with reference images plus up to three audio references
- Try it now: <https://kie.ai/vidu-q4>

Bring your characters to life with Vidu Q4 on KIE today. ✨

---

2026-10-08

General API

### 📢 Claude Haiku 5.5 Now Available on KIE — Anthropic's Fastest Model for Scale

https://docs.kie.ai/market/claude/claude-haiku-5-5

Dear developers and creators,

Claude Haiku 5.5 has landed on KIE. 💬 Anthropic's newest small model is the fastest in its current lineup, per Anthropic, and a big step up from Haiku 4.5 on agentic and reasoning benchmarks. Served on an Anthropic Messages-compatible endpoint, it is built for high-volume, latency-sensitive work such as classification, extraction, routing and sub-agents.

🌟 Key Features

- Speed first — The fastest model in Anthropic's current lineup, per Anthropic
- Big benchmark gains — 39.2% on Terminal-Bench 4.0 (vs 0.0% for Haiku 4.5) and 57.4% on Humanity's Last Exam with tools (vs 18.7%)
- Professional work — GDPval-AA v2.1 Elo 1620, up from 735
- Long context — 1M-token context, up to 128K output, knowledge cutoff June 2026
- Tools and thinking — Function calling with tool_use blocks; thinking via thinkingFlag

🚀 Get Started

- Anthropic Messages — Send requests to /claude/v1/messages, with streaming via server-sent events
- Output length — Set max_tokens to control length (defaults to 4096)
- Try it now: <https://kie.ai/claude-haiku-5-5>

Route your high-volume workloads through Claude Haiku 5.5 on KIE today. ✨

---

2026-10-07

General API

### 📢 Nano Banana 2.1 Now Available on KIE — Sharper Images, Cleaner Text

https://docs.kie.ai/market/google/nanobanana-2-1

Dear developers and creators,

Nano Banana 2.1 has landed on KIE. 🖼️ The latest update to Google's Nano Banana series delivers more realistic images, tighter prompt adherence, cleaner text rendering and stronger consistency across multi-turn edits. With fast generation at 1K, 2K and 4K, it fits image creation, editing, visual design, marketing materials and infographics.

🌟 Key Features

- Realism and accuracy — Better realism, prompt adherence and text rendering
- Character consistency — Stronger consistency across 1K, 2K and 4K outputs
- Multi-image fusion — Combine up to 10 reference images
- Multi-turn editing — Better consistency across successive edits

🚀 Get Started

- API docs — Parameters and examples: <https://docs.kie.ai/market/google/nanobanana-2-1>
- Try it now: <https://kie.ai/nano-banana-2-1>

Start creating with Nano Banana 2.1 on KIE today. ✨

---

2026-09-30

General API

### 📢 Claude Sonnet 5.5 Now Available on KIE — Sharper Coding, Clearer Writing

https://docs.kie.ai/market/claude/claude-sonnet-5-5

Dear developers and creators,

Claude Sonnet 5.5 has landed on KIE. 💬 Anthropic's latest Sonnet model raises the bar for coding, writing and everyday professional work, with early testers noting how quickly it understands a codebase.

It takes text and image input with a large context for extensive documents and long conversations, and suits well-defined projects such as fixing bugs, refining content and preparing work materials.

🌟 Key Features

- Coding gains — Improved over Sonnet 5; early testers note fast codebase understanding
- Natural writing — More natural writing and clearer communication
- Professional judgment — Better work and design judgment for reports and presentations
- Multimodal input — Text and image input
- Large context — Room for extensive documents and long conversations

🚀 Get Started

- Try it now: <https://kie.ai/claude-sonnet-5-5>

Ship cleaner code and clearer writing with Claude Sonnet 5.5 on KIE today. ✨

---

2026-09-30

General API

### 📢 GPT-6.1 Sol Now Available on KIE — Near-Astra Power for Complex Work

https://docs.kie.ai/market/chat/gpt-6-1-sol

Dear developers and creators,

GPT-6.1 Sol has landed on KIE. 💬 OpenAI positions its newest Sol model close to GPT-6 Astra on complex coding and professional work, with a context window of 1,050,000 tokens. Served on an OpenAI Responses-compatible endpoint, it accepts text, images and files and is ready for your most demanding coding and professional workloads.

🌟 Key Features

- Near-Astra performance — Positioned by OpenAI close to GPT-6 Astra on complex work
- Huge context — 1,050,000 tokens, per OpenAI
- Flexible input — Text, images (URL or base64) and files
- Reasoning control — low, medium (default), high, xhigh or max effort
- Tools and structure — Web search or function calling (one per request), plus strict JSON schema output

🚀 Get Started

- OpenAI Responses-compatible endpoint — Drop it into your existing Responses-style code
- Try it now: <https://kie.ai/gpt-6-1-sol>

Take on your most complex work with GPT-6.1 Sol on KIE today. ✨

---

2026-09-29

General API

### 📢 Seedream 5.0 Flash Now Available on KIE — Fast Image Generation and Editing

https://docs.kie.ai/market/seedream/5-flash-text-to-image

Dear developers and creators,

Seedream 5.0 Flash has landed on KIE. 🖼️ ByteDance's faster Seedream model keeps creative iteration moving: generate from text, edit from reference images with plain instructions, or point at exactly what to change with coordinates, boxes and arrows. A companion layer decomposition model splits images into editable layers, making it a strong fit for posters, localized visuals and design workflows.

🌟 Key Features

- Speed — Fast generation for quick creative iteration
- Generate or edit — Text-to-image, or edits from reference images with text instructions
- Marker-guided edits — Targeted edits guided by coordinates, selection boxes, arrows and other markers
- Multi-reference composition — Combine multiple reference images into one composition
- Multilingual text — Localized posters and text visuals
- Layer decomposition — Split an image into separate editable layers

🚀 Get Started

- Layer decomposition — Call the companion model seedream/5-flash-layer-decomposition
- Try it now: <https://kie.ai/seedream-5-0-flash>

Iterate faster with Seedream 5.0 Flash on KIE today. ✨

---

2026-09-28

General API

### 📢 Gemini 3.8 Flash-Lite TTS Now Available on KIE — Low-Latency Speech at Scale

https://docs.kie.ai/market/google/gemini-3-8-flash-lite-tts

Dear developers and creators,

Gemini 3.8 Flash-Lite TTS has landed on KIE. 🎙️ Google's low-latency text-to-speech model is optimized for high-volume production, turning text into natural, expressive speech in more than 100 languages with control over style, pace and tone. From single-speaker narration to multi-speaker dialogue, it powers read-aloud features, learning tools and bulk narration.

🌟 Key Features

- Low latency — Speech generation built for fast, scalable voice features
- Voice control — Speaking style, pace and tone
- Global reach — More than 100 languages
- Flexible casts — Single-speaker narration and multi-speaker dialogue

🚀 Get Started

- Try it now: <https://kie.ai/gemini-3.8-flash-lite-tts>

Give your product a voice with Gemini 3.8 Flash-Lite TTS on KIE today. ✨

---

2026-09-28

General API

### 📢 Gemini 3.8 Flash TTS Now Available on KIE — Expressive Voices for Pro Audio

https://docs.kie.ai/market/google/gemini-3-8-flash-tts

Dear developers and creators,

Gemini 3.8 Flash TTS has landed on KIE. 🎙️ Google's creative text-to-speech model delivers expressive speech with natural rhythm and emotion, and keeps a consistent voice identity across long narration and dialogue. With fine-grained control over tone, pace, accents and pronunciation in many languages, it is built for demanding audio production.

🌟 Key Features

- Expressive delivery — Natural rhythm and emotion
- Fine-grained control — Tone, pace, accents and pronunciation
- Consistent identity — The same voice across long narration and dialogue
- Multi-speaker — Single or multiple speakers in one request
- Multilingual — Broad coverage, including regional accents and dialects

🚀 Get Started

- API docs — Parameters and examples: <https://docs.kie.ai/market/google/gemini-3-8-flash-tts>
- Try it now: <https://kie.ai/gemini-3.8-flash-tts>

Bring your stories to life with Gemini 3.8 Flash TTS on KIE today. ✨

---

2026-09-28

General API

### 📢 Claude Opus 5.5 Now Available on KIE — Built for Long-Running Agentic Work

https://docs.kie.ai/market/claude/claude-opus-5-5

Dear developers and creators,

Claude Opus 5.5 has landed on KIE. 💬 The first model in Anthropic's Claude 5.5 family performs at the level of Claude Fable 5.1 on most work, per Anthropic, beats Claude Opus 5 on agentic coding benchmarks and generates output over 30% faster.

Served on an Anthropic Messages-compatible endpoint with a 1M-token context, it is built for long-running agentic coding and knowledge work.

🌟 Key Features

- Frontier-level work — Performs at the level of Claude Fable 5.1 on most work, per Anthropic
- Agentic coding — 66.4% on Terminal-Bench 4.0, 54.4% on FrontierCode v1.1 (Main), 57.8% on CursorBench 4.0 at max effort, all ahead of Claude Opus 5
- Knowledge work — GDPval-AA v2.1 Elo 1846 and 67.7% on Humanity's Last Exam with tools
- Long context — 1M-token context, up to 128K output, knowledge cutoff June 2026
- Faster output — Over 30% faster than Claude Opus 5, with adaptive thinking always on

🚀 Get Started

- Anthropic Messages — /claude/v1/messages, with function calling and streaming
- Output length — Set max_tokens to control length (defaults to 4096)
- Try it now: <https://kie.ai/claude-opus-5-5>

Hand your longest-running tasks to Claude Opus 5.5 on KIE today. ✨

---

2026-09-24

General API

### 📢 GPT-6 Sol and GPT-6 Luna Now Available on KIE — Depth or Speed, Your Pick

https://docs.kie.ai/market/chat/gpt-6-sol

Dear developers and creators,

GPT-6 Sol and GPT-6 Luna have landed on KIE. 💬 OpenAI trained both with similar methods as GPT-6 Astra: Sol takes on complex coding and agents, while Luna handles focused, high-volume tasks. Both run on an OpenAI Responses-compatible endpoint with a 1,050,000-token context, so you can match the right model to every job.

✨ GPT-6 Sol

- Coding and agents — 68.8% on DeepSWE v1.1 and 56.4% on Agents' Last Exam at max effort; 33.2% on AutomationBench at xhigh
- Accuracy — About half the factual mistakes of GPT-5.6 Sol on OpenAI's internal evaluation

✨ GPT-6 Luna

- Strong coding — 66.6% on DeepSWE v1.1 at max effort
- Built for volume — Summarization, information extraction and quick responses

🌟 Both Models

- Input — Text, image and file input with a 1,050,000-token context
- Reasoning control — low, medium (default), high, xhigh, max
- Tools and output — Web search or function calling (one type per request), JSON Schema output and streaming

🚀 Get Started

- OpenAI Responses — /codex/v1/responses
- Try it now: <https://kie.ai/gpt-6-sol-and-luna>

Pick your GPT-6 model and start building on KIE today. ✨

---

2026-09-23

General API

### 📢 Kimi K3 Now Available on KIE — Moonshot AI's Most Capable Model

https://docs.kie.ai/market/kimi/kimi-k3

Dear developers and creators,

Kimi K3 has landed on KIE. 💬 Moonshot AI's most capable model is built for long-horizon coding and knowledge work, pairing a 2.8T-parameter MoE with native visual understanding and a context of over one million tokens. Served on an OpenAI Responses-compatible endpoint, it posts strong scores across reasoning, coding and document benchmarks.

🌟 Key Features

- Scale — MoE with 2.8T total and 104B activated parameters; 1,048,576-token context
- Reasoning and coding — 93.5 on GPQA Diamond, 81.2 on FrontierSWE, 67.5 on DeepSWE, 77.8 on ProgramBench
- Native vision — Image input (public URL or base64); 81.6 on MMMU-Pro, 91.1 on OmniDocBench
- Adjustable reasoning — On by default, with low, medium or high effort
- Structured output — Function calling and JSON-schema output

🚀 Get Started

- OpenAI Responses-compatible endpoint — Use your existing Responses-style client
- Try it now: <https://kie.ai/kimi-k3>

Take on long-horizon work with Kimi K3 on KIE today. ✨

---

2026-09-23

General API

### 📢 DeepSeek V4.1 Flash Now Available on KIE — Efficient Reasoning with Native Vision

https://docs.kie.ai/market/deepseek-v4-1-flash

Dear developers and creators,

DeepSeek V4.1 Flash has landed on KIE. 💬 DeepSeek's efficient model brings reasoning, coding and native visual understanding together, and is reported ahead of DeepSeek-V4-Pro. A Causal Encoder-Decoder MoE design with a 1M-token context keeps it lean, and it runs on an OpenAI Responses-compatible endpoint for coding, analysis and image-aware workflows.

🌟 Key Features

- Efficient architecture — Causal Encoder-Decoder MoE: 552B total, 8B active for reading input, 16B for generating output
- Lighter memory — KV cache needs 1/4 the HBM of the previous generation
- Long context — 1M tokens
- Flexible thinking — On by default, seven effort levels from none to max, or turn it off
- Native vision — Image input via public URL or base64
- Structured output — Function calling and JSON or JSON-schema output

🚀 Get Started

- OpenAI Responses-compatible endpoint — Use your existing Responses-style client
- Try it now: <https://kie.ai/deepseek-v4-1-flash>

Do more with less using DeepSeek V4.1 Flash on KIE today. ✨

---

2026-09-22

General API

### 📢 Grok 4.7 Now Available on KIE — xAI's Most Capable Model Yet

https://docs.kie.ai/market/grok/grok-4-7

Dear developers and creators,

Grok 4.7 has landed on KIE. 💬 xAI's most capable model for coding and knowledge work runs on a new, larger base model than Grok 4.6 and improves on it across coding benchmarks. With a 500K-token context and text, image and file input in one message, it is ready for demanding coding and knowledge work on an OpenAI Responses-compatible endpoint.

🌟 Key Features

- Coding gains — 46.3% on CursorBench 4.0, 37.6% on Terminal-Bench 4.0, 71.0% on DeepSWE v1.1 at high effort, all up from Grok 4.6
- Knowledge work — 64.0% on EEBench, AA Briefcase v1.1 score of 1,657, 19.6% on Harvey Legal Agent Benchmark
- Long context — 500K tokens, knowledge cutoff May 2026
- Mixed input — Text, image and file input in one message
- Reasoning control — low, medium, high, xhigh

🚀 Get Started

- OpenAI Responses — /grok/v1/responses, with function calling, JSON Schema output and streaming
- Try it now: <https://kie.ai/grok-4-7>

Build with Grok 4.7 on KIE today. ✨

---

2026-09-10

Suno API

### ⚠️ Suno V5.5 Retired on KIE — Use Suno V6

https://docs.kie.ai/suno-api/generate-music

Dear developers and creators,

Suno V5_5 has been discontinued on KIE. ⚠️ At launch it brought more expressive music generation and personalization through the Suno API. Please use V6, V6_MINI or V6_WILD for new and existing requests.

⚠️ What Changed

- Discontinued — Suno V5_5 is no longer available on KIE
- What it offered — Richer, more emotionally nuanced music, reusable Voices and Custom Models tailored to your style

💡 What to Do

- Switch models — Use V6, V6_MINI or V6_WILD instead
- Suno API docs: <https://docs.kie.ai/suno-api/generate-music>
- Suno API model page and playground: <https://kie.ai/suno-api>

Thank you for creating music with Suno on KIE.

---

2026-09-10

General API

### 📢 Suno V6 Now Available on KIE — Three New Ways to Make Music

https://docs.kie.ai/suno-api/generate-music

Dear developers and creators,

Suno V6 has landed on KIE. 🎵 The Suno V6 series arrives in the KIE API with three models, V6, V6 Wild and V6 Mini, each tuned for a different music workflow. From polished, genre-spanning productions to bold creative experiments and quick idea sketches, there is a V6 option for every track.

🌟 Key Features

- V6 — The flagship for polished music and consistent performance across genres and styles
- V6 Wild — More varied, unexpected results for creative exploration
- V6 Mini — A faster, more efficient way to turn ideas into songs

🚀 Get Started

- Suno API — Supported parameters and integration examples are on the Suno API page
- Try it now: <https://kie.ai/suno-api>

Start making music with Suno V6 on KIE today. ✨

---

2026-09-09

General API

### 📢 GPT Image 2.5 Now Available on KIE — Sharper Images, Stronger Edits

https://docs.kie.ai/market/gpt/gpt-image-2-5-flare-text-to-image

Dear developers and creators,

GPT Image 2.5 has landed on KIE. 🖼️ The next step after GPT Image 2 delivers sharper visual quality, more natural lighting and textures, and stronger fidelity to your references across repeated edits. With Text-to-Image and Image-to-Image at 1K, 2K and 4K, it is built for creative design, product visuals and production assets.

🌟 Key Features

- Sharper quality — Sharper visuals and more precise refinement than GPT Image 2
- Natural look — More natural lighting and textures
- Edit consistency — Better consistency across repeated edits
- Instruction following — Improved subject consistency and instruction following for complex edits
- Output sizes — 1K, 2K and 4K

🚀 Get Started

- Text-to-Image — Generate from a prompt
- Image-to-Image — Edit or transform reference images
- Try it now: <https://kie.ai/gpt-image-2-5>

Create your next visuals with GPT Image 2.5 on KIE today. ✨

---

2026-09-05

General API

### 📢 GPT-6 Astra Now Available on KIE — OpenAI's Most Capable Model

https://docs.kie.ai/market/chat/gpt-6-astra

Dear developers and creators,

GPT-6 Astra has landed on KIE. 💬 OpenAI's most capable model is made for the most demanding work, combining advanced reasoning with strong coding and professional-task performance. With a 1,050,000-token context and text, image and file input on an OpenAI Responses-compatible endpoint, it is ready for your hardest problems.

🌟 Key Features

- Huge context — 1,050,000 tokens, per OpenAI
- Reasoning control — low, medium (default), high, xhigh, max
- Flexible input — Text, images (URL or base64) and files
- Tools — Web search or function calling, one per request
- Structured output — Strict JSON schema output

🚀 Get Started

- OpenAI Responses-compatible endpoint — Use your existing Responses-style client
- Try it now: <https://kie.ai/gpt-6-astra>

Bring your toughest work to GPT-6 Astra on KIE today. ✨

---

2026-09-03

General API

### 📢 Gemini 3.8 Flash Now Available on KIE — Google's Smartest Workhorse Model

https://docs.kie.ai/market/gemini/gemini-3-8-flash

Dear developers and creators,

Gemini 3.8 Flash has landed on KIE. 💬 Google's most intelligent workhorse model brings significant gains over Gemini 3.7 Flash in software engineering and multi-step reasoning, scoring 54.9% on HLE-Verified. With over a million input tokens, multimodal input and adjustable thinking, it is available on both the native Gemini endpoint and the OpenAI-compatible endpoint.

🌟 Key Features

- Big limits — 1,048,576-token input and 65,536-token output
- Reasoning — 54.9% on HLE-Verified
- Multimodal input — Text, images, video, audio, PDF
- Adjustable thinking — Low or high, with optional thought output
- Grounding and tools — Google Search grounding and function calling

🚀 Get Started

- Native Gemini — streamGenerateContent, with streaming
- OpenAI-compatible — Chat completions, with streaming
- Try it now: <https://kie.ai/gemini-3-8-flash>

Power your everyday workloads with Gemini 3.8 Flash on KIE today. ✨

---

2026-08-28

General API

### 📢 Gemini Omni 1.1 Flash Now Available on KIE — Video From 360P to 4K

https://docs.kie.ai/market/google/gemini-omni-flash-1-1

Dear developers and creators,

Gemini Omni 1.1 Flash has landed on KIE. 🎬 Google's video generation model gives you the full range of resolutions, from 360P to 4K, with video-input and no-video workflows in a single model. Pick the resolution and duration that fit each job, from fast drafts to final deliverables.

🌟 Key Features

- Resolutions — 360P, 720P, 1080P and 4K
- Workflows — Video-input and no-video generation
- Durations — 4s, 6s, 8s and 10s for no-video generation
- Right-sized output — Match resolution and duration to each job

🚀 Get Started

- Model ID — Call google/gemini-omni-flash-1-1 through the KIE API
- Try it now: <https://kie.ai/gemini-omni-1-1-flash>

Generate your next video with Gemini Omni 1.1 Flash on KIE today. ✨

---

2026-08-24

General API

### 📢 Wan 3.0 and Wan 3.0 Video Prime Now Available on KIE — 30-Second Video

https://docs.kie.ai/market/wan/3-0-video

Dear developers and creators,

Wan 3.0 and Wan 3.0 Video Prime have landed on KIE. 🎬 Alibaba's latest all-in-one video generation model creates videos up to 30 seconds with native audio, drawing on references from text, images, video, audio and even documents and webpages. Video Prime brings the same core capabilities with faster end-to-end generation for production at scale.

✨ Wan 3.0

- Long videos — Up to 30 seconds with Smart Duration
- Rich references — Text, images, videos, audio, keyframes, documents and webpages
- Consistency — Characters, products, objects, environments and styles stay consistent
- Native audio — Synchronized visuals, dialogue, sound effects and music

✨ Wan 3.0 Video Prime

- Same core — The same core capabilities as Wan 3.0
- Faster — Faster end-to-end generation, built for high-volume and production workflows

🚀 Get Started

- Wan 3.0 — Try it in the playground: <https://kie.ai/wan3.0-video>
- Wan 3.0 Video Prime — Plug it into your pipeline in minutes: <https://kie.ai/wan3.0-video-prime>

Tell longer stories with Wan 3.0 on KIE today. ✨

---

2026-08-17

General API

### 🚀 Seedance 2.5 Now Supports 1080P on KIE — 10-Bit Color for Pro Video

https://docs.kie.ai/market/bytedance/seedance-2-5

Dear developers and creators,

Seedance 2.5 now supports 1080P on KIE. ⚡ Generate video with higher fidelity, richer color and more natural detail, including 10-bit color depth for smoother gradients and more room in grading. It is built for professional creation and post-production.

✨ What's New

- 10-bit color — Smoother gradients, less banding, more detail in shadows and highlights for grading
- Sharper detail — Cleaner outlines and edges; clearer hair, fabric, skin and material detail
- Natural look — More natural lighting transitions and skin tones, with fewer overly smooth results

🚀 Get Started

- Output option — Select 1080P as the output resolution on Seedance 2.5
- See it in the playground and update your integration in minutes: <https://kie.ai/seedance-2-5>

Update your integration today and deliver Seedance 2.5 video in full 1080P. ✨

---

2026-08-14

General API

### 📢 Grok Imagine Image 2.0 Now Available on KIE — Image Generation with a Designer's Eye

https://docs.kie.ai/market/grok-imagine-image-2-0/text-to-image

Dear developers and creators,

Grok Imagine Image 2.0 has landed on KIE. 🖼️ xAI's image model plans typography and layout the way a designer would, and ranked second on Arena in both text-to-image and image editing, per xAI (as of Aug 7, 2026).

Four task endpoints cover generation, reference-based editing and region-level edits, so you can change exactly what you want and leave the rest untouched.

🌟 Key Features

- Text to Image — 1:1, 2:3, 3:2, 16:9 or 9:16
- Image Edit — 1 to 5 reference images and prompts up to 8,000 characters
- Segment Map — Split an image or a previous task into indexed regions
- Segment Edit — Change only the regions you pick

🚀 Get Started

- Unified task flow — Create tasks with createTask, then poll task details or set callBackUrl
- Try it now: <https://kie.ai/grok-imagine-image-2>

Design your next image with Grok Imagine Image 2.0 on KIE today. ✨

---

2026-08-14

General API

### ⚠️ Gemini 3.7 Flash Retired on KIE — Use Gemini 3.8 Flash

Dear developers and creators,

Gemini 3.7 Flash has been retired on KIE. ⚠️ Google has deprecated the model, and requests to it are now automatically served by Gemini 3.8 Flash, so existing integrations keep working.

⚠️ What Changed

- Automatic routing — Requests to gemini-3-7-flash (native) and gemini-3-7-flash-openai (OpenAI-compatible) are served by Gemini 3.8 Flash
- Same limits — Gemini 3.8 Flash keeps 1,048,576 input and 65,536 output tokens and the same input types

💡 What to Do

- Call it directly — Switch the model name to gemini-3-8-flash, and use Gemini 3.8 Flash for new integrations
- Gemini 3.8 Flash model page, docs and playground: <https://kie.ai/gemini-3-8-flash>

Thank you for building with KIE.

---

2026-08-14

General API

### 📢 Kling O3 Now Available on KIE — Flexible Video Up to 4K

https://docs.kie.ai/market/kling/v3-omni-text-to-video

Dear developers and creators,

Kling O3 has landed on KIE. 🎬 This flexible AI video model gives you multiple input modes, resolutions from 720P all the way up to 4K, and a choice of native audio, so one model can cover quick drafts and polished final cuts alike.

🌟 Key Features

- Resolutions — 720P, 1080P and 4K video generation
- Input modes — Video-input and no-video workflows
- Audio options — Native-audio and non-native-audio generation

🚀 Get Started

- Try it now: <https://kie.ai/kling-o3>

Start creating with Kling O3 on KIE today. ✨

---

2026-08-13

General API

### 📢 Grok 4.6 Now Available on KIE — Built for Long-Running Agents

https://docs.kie.ai/market/grok/grok-4-6

Dear developers and creators,

Grok 4.6 has landed on KIE. 💬 xAI builds on Grok 4.5 with a focus on long-running agents and ambitious interactive and visual work, and Grok 4.6 matches GPT-5.6 Sol on the Artificial Analysis Intelligence Index, per xAI.

It can take a product idea to a working first version, then refine it over rounds of feedback, all on an OpenAI Responses-compatible endpoint.

🌟 Key Features

- Coding — 69.9% on CursorBench v3.2, 65.9% on DeepSWE v1.1, 61.3% on FrontierCode v1.1 (Extended), at high effort
- Agents and knowledge work — GDPVal-AA v2 Elo 1753 and 57.5% on APEX-Agents, up from Grok 4.5
- Idea to product — Builds a working first version, then refines it over feedback rounds
- Long context — 500K tokens; text, image and file input

🚀 Get Started

- OpenAI Responses — /grok/v1/responses
- Controls — Reasoning effort low to xhigh, function calling, JSON Schema output and streaming
- Try it now: <https://kie.ai/grok-4-6>

Put Grok 4.6 to work on your agents on KIE today. ✨

---

2026-08-09

General API

### 📢 Seedance 2.5 Now Available on KIE — Longer Videos, More Creative Control

https://docs.kie.ai/market/bytedance/seedance-2-5

Dear developers and creators,

Seedance 2.5 has landed on KIE. 🎬 ByteDance's latest Seedance model generates 4 to 30 seconds of video in a single pass, takes up to 50 multimodal reference assets and adds synchronized audio, giving you precise control from the first frame to the last. It is built for storytelling and production video workflows.

🌟 Key Features

- Longer clips — 4 to 30 seconds in a single generation
- Rich references — Up to 50 images, videos and audio assets
- Frame control — First-frame and last-frame control
- Synchronized audio — Audio generated together with the video
- Precision editing — Improved reference understanding and precision video editing

🚀 Get Started

- Try it now: <https://kie.ai/seedance-2-5>

Tell your next story with Seedance 2.5 on KIE today. ✨

---

2026-08-06

General API

### 🚀 Seedream 5.0 Pro Now Supports Layer Decomposition on KIE — Every Layer Editable

https://docs.kie.ai/market/seedream/5-pro-layer-decomposition

Dear developers and creators,

Seedream 5.0 Pro now supports Layer Decomposition on KIE. ⚡ Turn a complex image into independent, editable layers such as background, foreground and key visual elements, making it easier to modify, redesign and reuse every part of a design.

✨ What's New

- Independent layers — Background, foreground and key visual elements become separate layers
- Faithful layers — Detail, structure and consistency are preserved in each layer
- Smart analysis — Complex compositions are analyzed to extract visual components

🚀 Get Started

- Select the model — Choose seedream/5-pro-layer-decomposition on the Seedream 5.0 Pro page
- See it in the playground and update your integration in minutes: <https://kie.ai/seedream-5-0-pro?model=seedream%2F5-pro-layer-decomposition>

Update your integration today and take your designs apart layer by layer. ✨

---

2026-08-03

General API

### 🚀 Grok Imagine Video Now Supports 1080P and Upscale on KIE — Sharper Every Frame

https://docs.kie.ai/market/grok-imagine/upscale

Dear developers and creators,

Grok Imagine Video now supports 1080P and Upscale on KIE. ⚡ Generate video directly in 1080P, or use the new Upscale feature to lift eligible 480P and 720P videos to full 1080P.

✨ What's New

- 1080P generation — Create videos in 1080P
- Upscale from 480P — Lift eligible videos to 1080P
- Upscale from 720P — Lift eligible videos to 1080P

🚀 Get Started

- Upscale — Works on eligible videos generated on KIE: <https://kie.ai/grok-imagine?model=grok-imagine%2Fupscale>
- See it in the playground and update your integration in minutes: <https://kie.ai/grok-imagine>

Update your integration today and deliver Grok Imagine video in 1080P. ✨

---

2026-08-03

General API

### 🚀 MiniMax H3 Now Supports 768P and Video Input on KIE — Faster Video Creation

https://docs.kie.ai/market/minimax-h3/reference-to-video

Dear developers and creators,

MiniMax H3 now supports 768P and video input on KIE. ⚡ The new 768P option gives you a faster route to video creation, and video input lets you start from existing footage.

✨ What's New

- 768P generation — A faster option for video creation
- Video input — Use a video as input

🚀 Get Started

- See it in the playground and update your integration in minutes: <https://kie.ai/minimax-h3>

Update your integration today and create faster with MiniMax H3. ✨

---

2026-07-31

API

### 📢 MiniMax H3 Now Available on KIE — One Video Model for Every Input

https://docs.kie.ai/market/minimax-h3/text-to-video

Dear developers and creators,

MiniMax H3 has landed on KIE. 🎬 This general-purpose multimodal video model understands text, images, video and audio in one workflow, covering generation, multimodal references, motion transfer and natural-language video editing. With native stereo audio, output up to 2K and clips from 4 to 15 seconds, it takes you from first draft to finished edit.

🌟 Key Features

- Unified input — Text, image, video and audio
- Native stereo audio — Paired with output up to 2K
- Flexible length — 4 to 15 seconds
- Reference and editing — Multimodal reference generation and natural-language video editing
- Precision — Strong instruction following, motion transfer and text presentation

🚀 Get Started

- Try it now: <https://kie.ai/minimax-h3>

Start creating with MiniMax H3 on KIE today. ✨

---

2026-07-27

General API

### 📢 Claude Opus 5 Now Available on KIE — Advanced Reasoning for Agentic Coding

https://docs.kie.ai/market/claude/claude-opus-5

Dear developers and creators,

Claude Opus 5 has landed on KIE. 💬 Anthropic's model for advanced reasoning, agentic coding, research and long-running tasks takes on complex problems and multi-step analysis. With long-context, multimodal input for documents, codebases, images and charts, it is built for software development, enterprise automation and professional workflows.

🌟 Key Features

- Deep reasoning — Complex problems, multi-step analysis and demanding professional tasks
- Agentic coding — Code generation, debugging, refactoring, code review and large development workflows
- Long context, multimodal — Documents, codebases, images and charts

🚀 Get Started

- Try it now: <https://kie.ai/claude-opus-5>

Build your next agent with Claude Opus 5 on KIE today. ✨

---

2026-07-23

General API

### 📢 Gemini 3.6 Flash Now Available on KIE — More Done with Fewer Tokens

https://docs.kie.ai/market/gemini/gemini-3-6-flash

Dear developers and creators,

Gemini 3.6 Flash has landed on KIE. 💬 Google's workhorse model for coding, knowledge work and multimodal tasks puts a strong focus on token efficiency, using about 17% fewer output tokens than Gemini 3.5 Flash while scoring higher on coding benchmarks. It is available on both the native Gemini endpoint and the OpenAI-compatible endpoint.

🌟 Key Features

- Limits — 1,048,576-token input and 65,536-token output
- Benchmarks — 49% on DeepSWE (Gemini 3.5 Flash: 37%), 63.9% on MLE Bench, GDPval-AA v2 Elo 1421
- Token efficiency — About 17% fewer output tokens than Gemini 3.5 Flash, up to 65% fewer on some benchmarks
- Multimodal input — Text, images, video, audio, PDF
- Thinking and tools — Adjustable thinking (low / high), Google Search grounding, function calling

🚀 Get Started

- Native Gemini — streamGenerateContent
- OpenAI-compatible — Chat completions
- Try it now: <https://kie.ai/gemini-3-6-flash>

Get more out of every token with Gemini 3.6 Flash on KIE today. ✨

---

2026-07-22

General API

### 🚀 Suno API Now Supports Custom Duration on KIE — Songs That Fit Your Slot

https://docs.kie.ai/suno-api/generate-music

Dear developers and creators,

Suno API now supports custom duration on KIE. ⚡ Set a target song length in seconds with the duration parameter on the Generate Music API, and skip the generate-and-check loops when a track has to fit a time slot.

✨ What's New

- Target length — duration from 10 to 360 seconds
- Supported models — V6, V6_MINI and V6_WILD (V5_5, the original launch model, has since been discontinued)
- Optional — Leave it out and the model picks the length as before
- Actual length returned — Each generated track still returns its actual duration

🚀 Get Started

- Custom mode only — Pass duration with custom_mode set to true; do not pass it in non-custom mode
- See it in the playground and update your integration in minutes: <https://kie.ai/suno-api?model=ai-music-api%2Fgenerate>

Update your integration today and get songs that fit right on time. ✨

---

2026-07-17

General API

### 📢 Gemini 3.1 Flash TTS Now Available on KIE — Fast, Expressive Speech

https://docs.kie.ai/market/google/gemini-3-1-flash-tts

Dear developers and creators,

Gemini 3.1 Flash TTS has landed on KIE. 🎙️ Google's fast, expressive text-to-speech model delivers natural, high-fidelity speech and lets you shape tone, emotion, speaking style, pacing and pronunciation with plain text instructions. It is a great fit for assistants, content creation, customer service and voice apps.

🌟 Key Features

- Natural voice — Expressive, high-fidelity speech
- Plain-text direction — Control tone, emotion, speaking style, pacing and pronunciation with simple instructions
- Speed — Fast speech generation for voice apps and assistants

🚀 Get Started

- Try it now: <https://kie.ai/gemini-3.1-flash-tts>

Give your app a voice with Gemini 3.1 Flash TTS on KIE today. ✨

---

2026-07-17

General API

### 📢 Gemini 2.5 Pro Preview TTS Now Available on KIE — Voices with Real Emotion

https://docs.kie.ai/market/google/gemini-2-5-pro-tts

Dear developers and creators,

Gemini 2.5 Pro Preview TTS has landed on KIE. 🎙️ Google's expressive speech generation brings advanced voice control and multi-speaker support, producing natural, emotionally rich speech with high audio quality. It is made for audiobooks, podcasts, storytelling, dubbing and conversational AI.

🌟 Key Features

- Emotional delivery — Natural, emotionally expressive speech with high audio quality
- Narration — Single-speaker narration
- Conversations — Realistic multi-speaker conversations
- Voice control — Advanced control over the voice

🚀 Get Started

- Try it now: <https://kie.ai/gemini-2.5-pro-preview-tts>

Tell your stories with Gemini 2.5 Pro Preview TTS on KIE today. ✨

---

2026-07-10

General API

### 📢 GPT-5.6 Sol, Terra and Luna Now Available on KIE — Three Tiers, One API

https://docs.kie.ai/market/chat/gpt-5-6-sol

Dear developers and creators,

GPT-5.6 Sol, Terra and Luna have landed on KIE. 💬 The GPT-5.6 lineup gives you three tiers to balance intelligence and speed, from advanced software engineering to everyday apps, with strong performance on complex planning, analysis and professional knowledge tasks. All three are available through an OpenAI-compatible API.

🌟 Key Features

- GPT-5.6 Sol — Flagship intelligence
- GPT-5.6 Terra — Balanced performance
- GPT-5.6 Luna — Fast, efficient inference
- Professional strength — Complex planning, analysis and professional knowledge tasks

🚀 Get Started

- OpenAI-compatible API — Works with your existing OpenAI SDKs
- Try it now: <https://kie.ai/gpt-5-6>

Pick the right GPT-5.6 tier for every job on KIE today. ✨

---

2026-07-09

General API

### 📢 Grok 4.5 Now Available on KIE — Fast, Token-Efficient Coding

https://docs.kie.ai/market/grok/grok-4-5

Dear developers and creators,

Grok 4.5 has landed on KIE. 💬 xAI's model for coding, agentic tasks and knowledge work was trained alongside Cursor, and it pairs fast output with lean token use. With a 500K-token context and text, image and file input, it is available on an OpenAI Responses-compatible endpoint.

🌟 Key Features

- Speed and efficiency — About 80 tokens per second; about 4.2x fewer output tokens than Claude Opus 4.8 (max effort) on SWE-Bench Pro
- Coding — 29.0% pass@1 on SWE Marathon and 62.0% on DeepSWE 1.0
- Long context — 500K tokens; text, image and file input
- Reasoning control — low, medium, high, xhigh
- Structured output — Function calling, JSON Schema output, streaming

🚀 Get Started

- OpenAI Responses — /grok/v1/responses
- API docs — <https://docs.kie.ai/39698622e0>
- Try it now: <https://kie.ai/grok-4-5>

Ship faster with Grok 4.5 on KIE today. ✨

---

2026-07-09

General API

### 📢 Seedream 5.0 Pro Now Available on KIE — Precise Edits, Native-Looking Text

https://docs.kie.ai/market/seedream/5-pro-text-to-image

Dear developers and creators,

Seedream 5.0 Pro has landed on KIE. 🖼️ It brings precise image editing and text-rich visual generation, refining exactly the area you choose without disturbing the rest of the composition. Headlines, labels, slogans and captions render in multiple languages and feel native to the design.

🌟 Key Features

- Targeted refinement — Edit specific areas or objects without disrupting the composition
- Text and color edits — Adjust text regions or color sections in place
- Multilingual text rendering — Headlines, labels, slogans and captions that feel native to the design

🚀 Get Started

- Try it now: <https://kie.ai/seedream-5-0-pro>

Create text-rich visuals with Seedream 5.0 Pro on KIE today. ✨

---

2026-07-08

General API

### 🚀 Suno API: Replace Section Custom Upload — Regenerate Just the Part You Choose

https://docs.kie.ai/suno-api/replace-section

Dear developers and creators,

Suno Replace Section now supports custom uploaded audio on KIE and SunoAPI. ⚡ Upload your own song and regenerate just the part you choose.

✨ What's New

- Custom upload — Use a local song or audio file directly for Replace Section
- Pick the range — Specify the time range to replace and generate new content for that section
- Targeted fixes — Remixing, partial rewriting, style adjustment and fixing specific parts of a track

🚀 Get Started

- KIE playground: <https://kie.ai/suno-api?model=ai-music-api%2Freplace-section>
- KIE docs: <https://docs.kie.ai/suno-api/replace-section>
- SunoAPI playground: <https://sunoapi.org/playground>
- SunoAPI docs: <https://docs.sunoapi.org/suno-api/replace-section>

Update your integration today and rework any section of your own tracks. ✨

---

2026-07-08

General API

### ⚠️ Grok 4.3 Retired on KIE — Use Grok 4.7

https://docs.kie.ai/market/grok/grok-4-7

Dear developers and creators,

Grok 4.3 has been retired on KIE. ⚠️ The model is no longer listed, and its model page now redirects to Grok 4.7.

⚠️ What Changed

- No longer listed — Grok 4.3 has been removed from the KIE model list
- Page redirect — <https://kie.ai/grok-4-3> now redirects to Grok 4.7

💡 What to Do

- Move to Grok 4.7 — Use it for new and existing integrations
- Grok 4.7 model page, docs and playground: <https://kie.ai/grok-4-7>

Thank you for building with KIE.

---

2026-07-08

General API

### 🚀 Suno API: Advanced Stem Separation — Isolate Selected Vocals and Instruments

https://docs.kie.ai/suno-api/separate-vocals

Dear developers and creators,

Suno API now supports Advanced Stem Separation on KIE and SunoAPI. ⚡ Separate selected vocals or instruments from a track and get finer control over every element of the mix.

✨ What's New

- Selected stems — Vocal and instrument separation for the stems you choose
- Ready for post — Separated results for remixing, editing, extraction and post-production
- Finer control — Work on individual audio elements

🚀 Get Started

- KIE playground: <https://kie.ai/suno-api?model=ai-music-api%2Fseparate-vocals>
- KIE docs: <https://docs.kie.ai/suno-api/separate-vocals>
- SunoAPI playground: <https://sunoapi.org/playground>
- SunoAPI docs: <https://docs.sunoapi.org/suno-api/separate-vocals-from-music>

Update your integration today and start remixing with clean stems. ✨

---

2026-07-01

General API

### 📢 Nano Banana 2 Lite Now Available on KIE — Fast Images at High Volume

https://docs.kie.ai/market/google/nano-banana-2-lite

Dear developers and creators,

Nano Banana 2 Lite has landed on KIE. 🖼️ The efficiency specialist of Google's Nano Banana family (Gemini 3.1 Flash-Lite Image) is built for low-latency image generation and editing at high volume, with text-to-image and reference-based editing in one task endpoint. Up to 10 references, 15 aspect ratios and 20,000-character prompts give you plenty of room to create.

🌟 Key Features

- One endpoint — Text-to-image and reference-based editing
- References — Up to 10 reference images per request
- Aspect ratios — 15 options, including 4:1, 1:4, 8:1, 1:8, or auto
- Long prompts — Up to 20,000 characters
- Output — Optimized for 1K (1024x1024); each task returns one JPEG

🚀 Get Started

- Text-to-image — Send a prompt alone
- Editing — Add image_urls to edit
- Try it now: <https://kie.ai/nano-banana-2-lite>

Scale your image pipeline with Nano Banana 2 Lite on KIE today. ✨

---

2026-07-01

General API

### 📢 Claude Sonnet 5 Now Available on KIE — The Most Agentic Sonnet Yet

https://docs.kie.ai/market/claude/claude-sonnet-5

Dear developers and creators,

Claude Sonnet 5 has landed on KIE. 💬 Anthropic's most agentic Sonnet model yet delivers performance close to Claude Opus 4.8, with strong planning, tool use and sustained multi-step work. It digs into legacy code and real pull requests to fix root causes, and runs on an Anthropic Messages-compatible endpoint with a 1M-token context.

🌟 Key Features

- Long context — 1M tokens, up to 128K output, knowledge cutoff January 2026
- Agentic work — Planning, tool use and sustained multi-step work; tools return tool_use blocks
- Sustained coding — Debugging and root-cause fixes, including legacy code and real pull requests
- Thinking on demand — Use thinkingFlag on harder requests
- Streaming — Server-sent events

🚀 Get Started

- Anthropic Messages — /claude/v1/messages
- Output length — Set max_tokens to control length (defaults to 4096)
- Try it now: <https://kie.ai/claude-sonnet-5>

Put Claude Sonnet 5 on your next agent on KIE today. ✨

---

2026-06-22

General API

### 📢 HappyHorse-1.1 Now Available on KIE — Smoother Motion, Sharper Prompt Understanding

https://docs.kie.ai/market/happyhorse-1-1/text-to-video

Dear developers and creators,

HappyHorse-1.1 has landed on KIE. 🎬 The next HappyHorse video model builds on HappyHorse-1.0 with better prompt understanding, smoother motion and stronger character consistency, so your scenes come out closer to what you pictured. With text-to-video, image-to-video and reference-to-video modes, it is built for creative production, brand content, product demos, storytelling and commercial video.

🌟 Key Features

- Sharper prompt understanding — Follows your descriptions more closely than HappyHorse-1.0
- Smoother motion — More fluid movement with stronger character consistency
- Higher-quality output — Improved overall video quality
- Better reference handling — Stronger understanding of reference images

🚀 Get Started

- Text-to-Video — Generate clips straight from a prompt
- Image-to-Video — Animate a starting image
- Reference-to-Video — Guide generation with reference images
- Try it now: <https://kie.ai/happyhorse-1-1>

Give your next video a smoother ride with HappyHorse-1.1 on KIE today. ✨

---

2026-06-18

General API

### 🚀 Grok Imagine Video Upgraded to 1.5 on KIE — Better Motion, Physics and Audio

https://docs.kie.ai/market/grok-imagine/text-to-video

Dear developers and creators,

Grok Imagine Video has been seamlessly upgraded from 1.0 to 1.5 on KIE. 🔄 Every existing integration now runs on 1.5 automatically, with more natural motion, more believable physics and audio that lands right on the action. No migration needed: the API call method and parameters stay exactly the same.

✨ What's New

- Better motion — More natural and stable movement across clips
- Better physics — Improved weight, momentum and scene consistency
- Better audio — Sound effects, ambience and speech aligned with the action
- Faster generation — Results come back sooner
- Stronger image-to-video — Better source-image consistency, lighting retention and cinematic motion control

🚀 Get Started

- Existing requests — Keep your current Grok Imagine calls, no migration needed
- See 1.5 in action in the playground in minutes: <https://kie.ai/grok-imagine>

Run your next prompt and see what 1.5 can do on KIE today. ✨

---

2026-06-18

General API

### 📢 Kling 3.0 Turbo Now Available on KIE — Faster Video Without Losing Quality

https://docs.kie.ai/market/kling/v3-turbo-text-to-video

Dear developers and creators,

Kling 3.0 Turbo has landed on KIE. 🎬 Kuaishou's faster model in the Kling 3.0 series cuts generation time while keeping visual quality, smooth motion and precise audio-visual synchronization. With text-to-video and image-to-video, it is built for teams who need polished clips with shorter turnaround.

🌟 Key Features

- Faster generation — Reduced generation time while keeping visual quality
- Smooth motion — Fluid movement with strong prompt adherence
- Audio-visual sync — Precise synchronization between sound and picture
- Balanced by design — Built to balance visual quality, motion, prompt adherence and sync

🚀 Get Started

- Text-to-Video — Generate videos from prompts
- Image-to-Video — Animate your source images
- Try it now: <https://kie.ai/kling-3-0-turbo>

Speed up your video pipeline with Kling 3.0 Turbo on KIE today. ✨

---

2026-06-16

General API

### 📢 Volcengine Video-to-Video Lip Sync Now Available on KIE — Re-Voice Any Video

https://docs.kie.ai/market/volcengine/video-to-video-lip-sync

Dear developers and creators,

Volcengine Video-to-Video Lip Sync has landed on KIE. 🎬 ByteDance Volcengine's model re-drives the mouth movements in an existing video to match a new vocal track, so one video plus one audio file becomes an MP4 ready for dubbing and voice replacement.

🌟 Key Features

- Two modes — lite (audio over 1 s, up to 240 s, looping controls) and basic (up to 210 s, scene segmentation and speaker identification)
- Wide video input — MOV, MP4, HDR or MKV, 360p to 1080p, up to 500MB, 24 to 60 fps (H.264 recommended)
- Audio-led output — 25 fps MP4 follows the audio: longer video is trimmed, shorter is looped
- Looping control — Lite mode can turn looping off, reverse it or set a start time
- Cleaner driving audio — separate_vocal suppresses background noise (audio in MP3, WAV, AAC, MP4 or OGG, up to 10MB)

🚀 Get Started

- Submit — Use the unified createTask endpoint, then poll the task detail endpoint or set callBackUrl
- Try it now: <https://kie.ai/volcengine-video-to-video-lip-sync>

Give your videos a new voice on KIE today. ✨

---

2026-06-16

General API

### 📢 OmniHuman-1.5 Now Available on KIE — Avatars That Move With the Meaning

https://docs.kie.ai/market/omnihuman-1-5

Dear developers and creators,

OmniHuman-1.5 has landed on KIE. 🎬 ByteDance's audio-driven avatar model makes people, pets and anime characters move with the rhythm and meaning of the speech, not just lip shapes. Send one image and one audio file and get back an MP4 of the subject speaking or moving in sync.

🌟 Key Features

- Flexible inputs — JPEG, PNG or WebP image up to 10MB, any aspect ratio kept; audio under 60 seconds (MP3, WAV, AAC, OGG or MP4, up to 10MB)
- Matched length — Output matches the audio length; 15 seconds or less recommended
- Multilingual prompt — Optional, up to 300 characters in Chinese, English, Japanese, Korean, Spanish or Indonesian
- Resolution and seed — 720 or 1080 (default), plus a seed for repeatable results

🚀 Get Started

- Multi-subject images — Run Subject Detection for up to 5 subject masks, then pass masks so only the chosen subject speaks
- Fast mode — Turn on pe_fast_mode to trade some quality for speed
- Try it now: <https://kie.ai/omnihuman-1-5>

Give your characters a voice with OmniHuman-1.5 on KIE today. ✨

---

2026-06-15

General API

### 🚀 Seedance 1.5 Pro Now Supports 4–12s Custom Duration on KIE — Clips at Any Length

https://docs.kie.ai/market/bytedance/seedance-1-5-pro

Dear developers and creators,

Seedance 1.5 Pro now supports custom video duration from 4s to 12s on KIE. ⚡ Instead of fitting your story into fixed lengths, you can now pick any duration in that range, bringing the options in line with the official capability.

✨ What's New

- Any length from 4s to 12s — Choose the exact duration per request
- Official range — Duration options now match the official capability
- More flexibility — Easier to fit clips into different video generation workflows

🚀 Get Started

- Duration — Set the duration you need in your Seedance 1.5 Pro request
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/seedance-1-5-pro>

Update your integration today and let every clip run exactly as long as it should. ✨

---

2026-06-10

General API

### 🚀 Veo 3.1 Reference to Video Now Supports Lite Mode on KIE — Iterate at Volume

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

Veo 3.1 Reference to Video now supports Lite mode on KIE. ⚡ Lite mode is a lighter option for high-volume generation, quick testing and rapid iteration, while reference images keep your image-to-video results stable and flexible.

✨ What's New

- Lite mode — Now available for Veo 3.1 Reference to Video
- Reference images — More stable, flexible image-to-video creation
- Built for iteration — Suited to high-volume runs, quick tests and rapid iteration

🚀 Get Started

- Mode — Pick Lite mode in your Veo 3.1 Reference to Video request
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/veo-3-1>

Update your integration today and iterate faster with Veo 3.1 Lite mode. ✨

---

2026-06-10

General API

### 📢 Claude Fable 5 Now Available on KIE — Mythos-Class Intelligence for General Use

https://docs.kie.ai/market/claude/claude-fable-5

Dear developers and creators,

Claude Fable 5 has landed on KIE. 💬 Anthropic's Mythos-class model, made safe for general use, brings capabilities beyond any model Anthropic had made generally available, and per Anthropic it is state of the art on nearly all tested benchmarks. With a 1M-token context and always-on adaptive thinking, it is built for complex analysis, document reasoning and financial analysis.

🌟 Key Features

- Benchmark leader — Highest Hebbia Finance Benchmark score and the top frontier result on Cognition's FrontierCode, even at medium effort (Anthropic)
- Long context — 1M-token context and up to 128K output
- Adaptive thinking — Always on, with no extra setup
- Fresh knowledge — Knowledge cutoff January 2026

🚀 Get Started

- Messages API — Anthropic Messages-compatible endpoint at /claude/v1/messages
- Conversations — Multi-turn via messages; set stream to true for streaming
- Length — max_tokens controls output length (default 4096)
- Note — Function calling and Claude Code are not supported for this model on KIE
- Try it now: <https://kie.ai/claude-fable-5>

Put Claude Fable 5 to work on your hardest analysis on KIE today. ✨

---

2026-06-01

General API

### 📢 Grok Imagine Video 1.5 Preview Now Available on KIE — Video and Audio Together

https://docs.kie.ai/market/grok-imagine/1-5-preview

Dear developers and creators,

Grok Imagine Video 1.5 Preview has landed on KIE. 🎬 xAI's video generation model creates high-quality video together with a matching audio track, with strong visual consistency and prompt following. It is offered as a standalone model, grok-imagine-video-1-5-preview, and the main Grok Imagine Video endpoint has since been upgraded to 1.5 as well.

🌟 Key Features

- Synchronized audio — Video generated together with a matching audio track
- Visual consistency — High-quality video with strong consistency and prompt following
- Image-to-video — Consistent, high-quality motion from your source images

🚀 Get Started

- Model — Set the model to grok-imagine-video-1-5-preview
- Docs — Full parameters: <https://docs.kie.ai/market/grok-imagine/1-5-preview>
- Try it now: <https://kie.ai/grok-imagine-video-1.5>

Hear and see your next idea with Grok Imagine Video 1.5 Preview on KIE today. ✨

---

2026-05-29

General API

### 📢 Claude Opus 4.8 Now Available on KIE — Built for Hard Coding and Deep Reasoning

https://docs.kie.ai/market/claude/claude-opus-4-8

Dear developers and creators,

Claude Opus 4.8 has landed on KIE. 💬 Anthropic's model for state-of-the-art coding, deep reasoning, multi-step agentic workflows and long-context processing is built to take on complex engineering work. With a context window of over 1M tokens, it handles large codebases, lengthy documents and research corpora.

🌟 Key Features

- Coding — Complex software engineering, debugging, multi-file code review and agentic development
- Long context — 1M+ token context for large codebases, lengthy documents and research corpora
- Deep reasoning — Built for multi-step agentic workflows

🚀 Get Started

- Model page — Endpoint, parameters and playground are all on the model page
- Try it now: <https://kie.ai/claude-opus-4.8>

Bring your toughest engineering work to Claude Opus 4.8 on KIE today. ✨

---

2026-05-29

General API

### ⚠️ Gemini 3.5 Flash Retired on KIE — Use Gemini 3.6 Flash

Dear developers and creators,

Gemini 3.5 Flash has been retired on KIE. ⚠️ In October 2026 Google retired Gemini 3.5 Flash, Google's Flash model for frontier-level intelligence at higher speed, and it is no longer available on KIE. Please move your integrations to Gemini 3.6 Flash.

⚠️ What Changed

- Retired — Gemini 3.5 Flash is no longer available on KIE
- What it offered — 1,048,576 input and 65,536 output tokens per request; text, image, video, audio and PDF input; low or high thinking level; Google Search grounding and function calling
- Endpoints — Its native Gemini and OpenAI-compatible endpoints no longer serve this model

💡 What to Do

- Migrate — Move new and existing integrations to Gemini 3.6 Flash
- Gemini 3.6 Flash model page, docs and playground: <https://kie.ai/gemini-3-6-flash>

Thank you for building with Gemini on KIE.

---

2026-05-26

General API

### 🚀 Veo Now Supports 4s, 6s and 8s Duration on KIE — Choose Your Clip Length

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

Veo now supports selectable video duration on KIE. ⚡ Choose a 4s, 6s or 8s generation length per request, so each clip fits the creative or production need in front of you.

✨ What's New

- Three lengths — 4s, 6s and 8s
- Per-request choice — Set the length on each call
- More flexibility — Fits different creative and production needs

🚀 Get Started

- Duration — Pick the length in your Veo request
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/veo-3-1>

Update your integration today and give every clip the length it deserves. ✨

---

2026-05-15

General API

### 🚀 Suno API: Custom Voice Creation and Voice Cloning — Your Voice in Every Track

https://docs.kie.ai/suno-api/suno-voice-generate

Dear developers and creators,

The Suno API now supports custom voice creation and voice cloning on KIE. 🎵 Create a voice via API and use its Voice ID in music generation tasks, opening the door to voice cloning, personalized vocals and new kinds of music creation.

✨ What's New

- Custom voices — Create custom voices and clone voices through the API
- Voice ID — Use the resulting Voice ID in music generation tasks
- Availability check — Check Availability API shows whether a voice is still valid
- Validity period — Created voices remain valid for a limited period

🚀 Get Started

- Step 1 — Call Generate Verification Phrase API to get a phrase
- Step 2 — Record the phrase, then call Create Custom Voice API to get a Voice ID
- Step 3 — Use the Voice ID in music generation tasks
- Expired voice — Call Regenerate Verification Phrase API and create it again
- Explore it in the playground and start creating in minutes: <https://kie.ai/suno-api?model=ai-music-api%2Fgenerate-voice>

Update your integration today and put your own voice into every track. ✨

---

2026-05-11

General API

### 🚀 Kling AI Avatar 2.0 Now Supports 5-Minute Audio on KIE — Longer Talking Avatars

https://docs.kie.ai/market/kling/ai-avatar-standard

Dear developers and creators,

Kling AI Avatar 2.0 now supports uploaded audio up to 5 minutes on KIE, up from 15 seconds. ⚡ That opens the door to longer talking-avatar videos and extended voice-driven content from a single upload.

✨ What's New

- Longer audio — Maximum audio duration raised from 15 seconds to 5 minutes
- Longer formats — Suited to longer talking-avatar videos and extended voice-driven content

🚀 Get Started

- Processing time — Longer audio needs significantly more processing time; long generations may take tens of minutes depending on upstream resources
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/kling-ai-avatar>

Update your integration today and let your avatars say more. ✨

---

2026-05-07

General API

### 📢 Claude Opus 4.7 Now Available on KIE — Hardest Coding Tasks, Less Supervision

https://docs.kie.ai/market/claude/claude-opus-4-7

Dear developers and creators,

Claude Opus 4.7 has landed on KIE. 💬 Anthropic's notable improvement on Opus 4.6 in advanced software engineering is built for the hardest coding tasks with less supervision, so you can hand off more of the work. It is served through an Anthropic Messages-compatible endpoint with function calling and streaming.

🌟 Key Features

- Stronger coding — 70% on CursorBench, up from 58% for Opus 4.6 (Anthropic)
- Knowledge work — 90.9% on Harvey's BigLaw Bench at high effort; 21% fewer errors than Opus 4.6 on Databricks OfficeQA Pro
- Closer instruction following — Prompts written for older models may need re-tuning
- Long context — 1M-token context, up to 128K output, knowledge cutoff January 2026

🚀 Get Started

- Messages API — /claude/v1/messages
- Tools — Define tools via input_schema; calls return as tool_use blocks
- Thinking and streaming — thinkingFlag enables thinking; set stream to true for server-sent events
- Length — max_tokens controls output length (default 4096)
- Try it now: <https://kie.ai/claude-opus-4-7>

Hand your hardest coding tasks to Claude Opus 4.7 on KIE today. ✨

---

2026-04-28

General API

### 📢 HappyHorse-1.0 Now Available on KIE — Four Video Modes With Audio Built In

https://docs.kie.ai/market/happyhorse/text-to-video

Dear developers and creators,

HappyHorse-1.0 has landed on KIE. 🎬 Alibaba ATH's video model turns text and images into video with audio support and multilingual capability, covering both creation and editing in one place. With four modes, it is built for creative and commercial video workflows.

🌟 Key Features

- Four modes — Text-to-video, image-to-video, reference-to-video and video edit
- Audio support — Video comes with audio
- Multilingual — Works across multiple languages

🚀 Get Started

- Modes — Pick the mode that fits your workflow
- Try it now: <https://kie.ai/happyhorse-1-0>

Start creating with HappyHorse-1.0 on KIE today. ✨

---

2026-04-27

General API

### 📢 GPT-5.5 Now Available on KIE — Big Gains in Agentic Coding and Knowledge Work

https://docs.kie.ai/market/chat/gpt-5-5

Dear developers and creators,

GPT-5.5 has landed on KIE. 💬 OpenAI's model delivers its biggest gains in agentic coding, knowledge work and early scientific research, ready to take on longer, harder tasks. It is served through an OpenAI Responses-compatible endpoint with a 1,050,000-token context.

🌟 Key Features

- Agentic coding — 82.7% on Terminal-Bench 2.0 and 58.6% on SWE-Bench Pro (OpenAI)
- Professional work — Wins or ties professionals on 84.9% of GDPval tasks; 84.4% on BrowseComp
- Efficient — Matches GPT-5.4 per-token latency and uses fewer tokens on the same Codex tasks
- Multimodal input — Text, image (input_image) and file (input_file) input

🚀 Get Started

- Responses API — /codex/v1/responses
- Reasoning — reasoning.effort: low, medium, high or xhigh
- Tools — Built-in web_search or your own functions (one type per request)
- Structured output — JSON Schema via text.format; streaming as server-sent events
- Try it now: <https://kie.ai/gpt-5-5>

Put GPT-5.5 on your hardest workflows on KIE today. ✨

---

2026-04-27

General API

### 🚀 Kling 3.0 Now Supports 4K Video Generation on KIE — Ultra-HD in Every Frame

https://docs.kie.ai/market/kling/kling-3-0

Dear developers and creators,

Kling 3.0 now supports 4K video generation on KIE. ⚡ The existing model can now deliver ultra-high-definition output, so your clips stay crisp on the biggest screens.

✨ What's New

- 4K output — Ultra-high-definition video generation
- Same model — Available on the existing Kling 3.0 model

🚀 Get Started

- Resolution — Select 4K output in your Kling 3.0 request
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/kling-3-0>

Update your integration today and take your videos to 4K. ✨

---

2026-04-21

General API

### 📢 GPT Image 2 Now Available on KIE — Sharper Text, Cleaner Edits, Realer Images

https://docs.kie.ai/market/gpt/gpt-image-2-text-to-image

Dear developers and creators,

GPT Image 2 has landed on KIE. 🖼️ OpenAI's next-generation image model delivers more realistic outputs, cleaner editing and sharper text rendering, built for higher-quality creative, commercial and design-ready workflows. With text-to-image and image-to-image, it covers both fresh creation and editing.

🌟 Key Features

- Realism — More realistic outputs
- Editing — Cleaner image editing
- Text rendering — Sharper text in images
- Product visuals — More refined product visuals

🚀 Get Started

- Text to Image — Create from a prompt
- Image to Image — Transform an existing image
- Try it now: <https://kie.ai/gpt-image-2>

Create your next design-ready visual with GPT Image 2 on KIE today. ✨

---

2026-04-17

General API

### 🚀 Seedance 2 Now Supports 1080p on KIE — Sharper Detail in Every Shot

https://docs.kie.ai/market/bytedance/seedance-2

Dear developers and creators,

Seedance 2 now supports 1080p video generation on KIE. ⚡ Higher-resolution output brings sharper details and improved clarity to every clip.

✨ What's New

- 1080p output — Higher-resolution video generation
- Clarity — Sharper details and improved visual quality

🚀 Get Started

- Resolution — Choose 1080p in your Seedance 2 request
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/seedance-2-0>

Update your integration today and bring your Seedance 2 videos to 1080p. ✨

---

2026-04-09

General API

### 🚀 Grok Imagine Text to Image Now Supports Quality Mode on KIE — Draft Fast, Finish Fine

https://docs.kie.ai/market/grok-imagine/text-to-image

Dear developers and creators,

Grok Imagine Text to Image now supports Quality Mode on KIE. ⚡ Quality Mode prioritizes quality and precision, while speed mode stays available for latency-sensitive, high-volume requests. Switch with a single boolean on the existing endpoint, with no new model name required.

✨ What's New

- Quality Mode — Prioritizes quality and precision
- Speed mode — Still available for latency-sensitive, high-volume requests
- Same parameters — prompt, aspect_ratio (1:1, 2:3, 3:2, 16:9, 9:16) and optional nsfw_checker work the same in both modes

🚀 Get Started

- Switch — Set enable_pro to true in the input of grok-imagine/text-to-image; false or omitted means speed mode
- Per call — Draft in speed mode, finalize in Quality Mode
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/grok-imagine>

Update your integration today and choose speed or quality on every call. ✨

---

2026-04-07

General API

### 📢 Wan 2.7 Video Suite Now Available on KIE — Four Modes, One Pipeline

https://docs.kie.ai/market/wan/2-7-text-to-video

Dear developers and creators,

Wan 2.7 Video has landed on KIE. 🎬 Alibaba Tongyi Lab's all-in-one video suite brings text-to-video, image-to-video, reference-to-video and video editing together, taking text, image, video and audio inputs in one pipeline. With smooth, coherent output at 720p and 1080p, it is built for creative production, storytelling and content automation.

🌟 Key Features

- Four modes — Text-to-video, image-to-video, reference-to-video and video editing
- Multimodal inputs — Text, image, video and audio
- HD output — Smooth, coherent video at 720p and 1080p
- Consistency — Stable, consistent generation across modes

🚀 Get Started

- Use cases — Suited to creative production, storytelling and content automation; performance varies with task complexity and load
- Try it now: <https://kie.ai/wan-2-7-video>

Build your whole video workflow on Wan 2.7 on KIE today. ✨

---

2026-04-03

General API

### 📢 Seedance 2.0 and 2.0 Fast Now Available on KIE — Lifelike Multi-Shot Video

https://docs.kie.ai/market/bytedance/seedance-2

Dear developers and creators,

Seedance 2.0 and Seedance 2.0 Fast have landed on KIE. 🎬 ByteDance's multimodal video model delivers fast, high-quality generation, with lifelike virtual humans and characters that stay consistent across multi-shot sequences. Both take text, image, video and audio references and produce native audio.

✨ Seedance 2.0

- Virtual humans — Lifelike virtual human videos with consistent identity across scenes
- Multi-shot coherence — Character and visual coherence across multi-shot sequences
- Generation time — Average about 10 minutes

✨ Seedance 2.0 Fast

- Same multimodal inputs — Text, image, video and audio references with native audio output
- Generation time — Average about 5 minutes, for when turnaround matters

🚀 Get Started

- Timing — Actual times vary with workload and task complexity
- Try Seedance 2.0 and 2.0 Fast in the playground and plug them into your pipeline in minutes: <https://kie.ai/seedance-2-0>

Tell your next multi-shot story with Seedance 2.0 on KIE today. ✨

---

2026-04-02

General API

### 📢 Wan 2.7 Image Series Now Available on KIE — Precise Edits, Faithful Visuals

https://docs.kie.ai/market/wan/2-7-image

Dear developers and creators,

The Wan 2.7 Image series has landed on KIE. 🖼️ Built for visual fidelity and precision, it lets you control the color palette and edit precisely by selecting a region or describing the change in natural language. It comes in Pro and Standard editions with up to 4 images per request.

🌟 Key Features

- Two editions — Pro and Standard
- Batch output — Up to 4 images per request
- Color control — Set the color palette
- Precise editing — Edit by region selection and natural-language commands

🚀 Get Started

- Edition — Choose the Pro or Standard edition
- Try it now: <https://kie.ai/wan-2-7-image>

Shape every detail of your images with Wan 2.7 on KIE today. ✨

---

2026-04-01

General API

### 🚀 Grok Imagine Now Supports 6–30s Custom Duration on KIE — Any Length You Need

https://docs.kie.ai/market/grok-imagine/text-to-video

Dear developers and creators,

Grok Imagine now supports fully adjustable video length on KIE. ⚡ Pick any duration from 6 to 30 seconds, so short hooks and longer scenes come from the same model.

✨ What's New

- Custom duration — Any length from 6 to 30 seconds
- Per request — Set the length on each call

🚀 Get Started

- Duration — Set the length you need per request
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/grok-imagine>

Update your integration today and make every clip exactly as long as your story needs. ✨

---

2026-04-01

Veo 3 API

### 📢 Veo 3.1 Lite Now Available on KIE — Veo 3.1 Fast Speed, Built for Volume

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

Veo 3.1 Lite has landed on KIE. 🎬 Google's lighter Veo video model runs at the same speed as Veo 3.1 Fast, with background audio included by default. It runs on the Veo 3.1 endpoint and covers text-to-video, image-to-video and reference-to-video in 4, 6 or 8 second clips.

🌟 Key Features

- Text and image to video — Image-to-video via FIRST_AND_LAST_FRAMES_2_VIDEO with one first frame, or first and last frames
- Reference to video — REFERENCE_2_VIDEO with 1 to 3 reference images for an 8-second clip
- Flexible clips — 4, 6 or 8 seconds
- Formats — 16:9, 9:16 or Auto, at 720p (default) or 1080p
- Audio — Background audio included by default

🚀 Get Started

- Model — Keep the model as veo-3-1 and set input.model to veo3_lite
- Try it now: <https://kie.ai/veo-3-1>

Scale up your video generation with Veo 3.1 Lite on KIE today. ✨

---

2026-03-26

General API

### 🚀 Grok Imagine Now Supports Extend and Multi-Image Input on KIE — Keep Scenes Going

https://docs.kie.ai/market/grok-imagine/extend

Dear developers and creators,

Grok Imagine now supports Extend and multi-image upload on KIE. ⚡ Continue and expand an existing video generation instead of starting over, and feed more images into each request for richer references.

✨ What's New

- Extend — Continue and expand existing video generations
- Image-to-image — Up to 5 images per request
- Image-to-video — Up to 7 images per request

🚀 Get Started

- Extend — Pick the Extend model to continue a video
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/grok-imagine?model=grok-imagine%2Fextend>

Update your integration today and keep your best scenes going. ✨

---

2026-03-24

General API

### 🚀 Suno API: Sounds Generation — Custom Audio and Loops From a Prompt

https://docs.kie.ai/suno-api/generate-sounds

Dear developers and creators,

The Suno API now supports prompt-based sound generation on KIE. 🎵 Describe what you need and get custom audio for a wide range of creative uses, from background music to ambient loops, with tempo and pitch under your control.

✨ What's New

- Prompt to audio — Custom audio from simple prompts
- Loop playback — For background music and ambient loops
- Musical control — BPM (tempo) and Key (pitch)
- Lyric subtitles — Optional lyric subtitle capture for post-processing

🚀 Get Started

- Control — Set BPM and Key in your request for tighter control
- Explore it in the playground and start creating in minutes: <https://kie.ai/suno-api?model=ai-music-api%2Fsounds>

Update your integration today and sound out your next idea. ✨

---

2026-03-18

General API

### 📢 Claude Opus 4.6, Sonnet 4.6 and More Now Available on KIE — Three Tiers, One Endpoint

https://docs.kie.ai/market/claude/claude-opus-4-6

Dear developers and creators,

Five Claude 4 series models have landed on KIE. 💬 Anthropic's three tiers are now in one place: Haiku for fast high-volume work, Sonnet for everyday coding and analysis, and Opus for the most demanding tasks. All five share one Anthropic Messages-compatible endpoint, so switching tiers is a one-line change.

✨ Claude Haiku 4.5

- Context — 200K context, up to 64K output
- Thinking — Extended thinking

✨ Claude Sonnet 4.6 and 4.5

- Sonnet 4.6 — 1M context, up to 128K output, adaptive thinking, knowledge cutoff August 2025
- Sonnet 4.5 — 200K context, up to 64K output, extended thinking

✨ Claude Opus 4.6 and 4.5

- Opus 4.6 — 1M context, up to 128K output, adaptive thinking
- Opus 4.5 — 200K context, up to 64K output, extended thinking

🚀 Get Started

- Messages API — /claude/v1/messages; set model to claude-haiku-4-5, claude-sonnet-4-5, claude-sonnet-4-6, claude-opus-4-5 or claude-opus-4-6
- Options — Tools via input_schema, thinkingFlag for thinking, stream for server-sent events, max_tokens (default 4096)
- Try it now: <https://kie.ai/claude-sonnet-4-6>

Pick the right Claude for every job on KIE today. ✨

---

2026-03-16

General API

### 📢 Qwen Image 2.0 Now Available on KIE — Generate and Edit in One Model

https://docs.kie.ai/market/qwen2/image-edit

Dear developers and creators,

Qwen Image 2.0 has landed on KIE. 🖼️ Alibaba Cloud's 7B unified model brings image generation and editing together, rendering native 2048 × 2048 images and bilingual text that holds up in long copy, artistic fonts and complex layouts. It is built for posters, e-commerce assets, social media and text-heavy images.

🌟 Key Features

- Native 2K — 2048 × 2048 generation
- Bilingual text — Long copy, artistic fonts and complex layouts
- Natural-language editing — In-painting, object manipulation and style transfer
- One model — Creation and editing without switching models

🚀 Get Started

- Docs — Image editing reference: <https://docs.kie.ai/market/qwen2/image-edit>
- Try it now: <https://kie.ai/qwen-image-2>

Put your words and visuals together with Qwen Image 2.0 on KIE today. ✨

---

2026-03-10

General API

### 📢 Kling 3.0 Motion Control Now Available on KIE — Real Motion for Any Character

https://docs.kie.ai/market/kling/motion-control-v3

Dear developers and creators,

Kling 3.0 Motion Control has landed on KIE. 🎬 Kuaishou's model transfers real human motion, gestures and facial expressions from a reference video onto a character image, with more realistic movement and stronger temporal consistency. It is built for character animation, storytelling and cinematic motion control.

🌟 Key Features

- Full performance transfer — Motion, gestures and facial expressions from the reference video
- Realistic movement — More realistic motion on your character
- Smoother dynamics — More fluid movement throughout
- Temporal consistency — Stronger consistency from frame to frame

🚀 Get Started

- Inputs — Provide a reference video and a character image
- Try it now: <https://kie.ai/kling-3-motion-control>

Put your characters in motion with Kling 3.0 Motion Control on KIE today. ✨

---

2026-03-09

General API

### ⚠️ OpenAI Codex Models No Longer Available on KIE

Dear developers and creators,

The OpenAI Codex models announced here are no longer listed in the KIE model catalog. ⚠️ At launch they offered code generation, debugging and support for large-scale software projects through an OpenAI-compatible API.

⚠️ What Changed

- Removed from catalog — GPT-5 Codex, GPT-5.3 Codex, GPT-5.2 Codex and GPT-5.1 Codex are no longer listed
- What they offered — Code generation across multiple languages, debugging, refactoring and architecture assistance

💡 What to Do

- Alternative — For agentic coding, GPT-5.5 is available through the OpenAI Responses-compatible endpoint /codex/v1/responses
- GPT-5.5 model page, docs and playground: <https://kie.ai/gpt-5-5>

Thank you for building with KIE.

---

2026-03-01

General API

### 📢 GPT-5.2 Now Available on KIE — Built for Professional Knowledge Work

https://docs.kie.ai/market/chat/gpt-5-2

Dear developers and creators,

GPT-5.2 has landed on KIE. 💬 OpenAI's model series for professional knowledge work brings gains in long-context understanding, vision and multi-step tasks, with 30% fewer responses with errors than GPT-5.1 Thinking. It is available for chat through an OpenAI Chat Completions-compatible endpoint.

🌟 Key Features

- Expert-level work — GPT-5.2 Thinking beats or ties professionals on 70.9% of GDPval tasks (OpenAI)
- Coding and reasoning — 80.0% SWE-bench Verified, 55.6% SWE-Bench Pro, 52.9% ARC-AGI-2 (Verified)
- Long context — 400K-token context, up to 128K output

🚀 Get Started

- Chat Completions — /gpt-5-2/v1/chat/completions
- Vision and search — Images via image_url content blocks; web_search tool for up-to-date answers
- Reasoning — reasoning_effort: low, or high (default)
- Try it now: <https://kie.ai/gpt-5-2>

Bring GPT-5.2 into your professional workflows on KIE today. ✨

---

2026-03-01

General API

### 📢 Nano Banana 2 Now Available on KIE — Pro-Series Intelligence at Fast Speed

https://docs.kie.ai/market/google/nanobanana2

Dear developers and creators,

Nano Banana 2 has landed on KIE. 🖼️ It brings Pro-series intelligence with fast generation: accurate real-world landmarks, clean text for posters, mockups and diagrams, and stable characters across complex scenes. Choose your aspect ratio and a resolution from 1K to 4K on every request.

🌟 Key Features

- Real-world accuracy — More accurate rendering of real-world landmarks and specific subjects
- Clean text — Reliable text for posters, mockups and diagrams
- Scene consistency — Stable characters and objects across complex scenes, up to 14 elements
- Flexible output — Multiple aspect ratios, resolutions from 1K to 4K

🚀 Get Started

- Output — Choose aspect ratio and resolution per request
- Try it now: <https://kie.ai/nano-banana-2>

Create your next scene with Nano Banana 2 on KIE today. ✨

---

2026-02-25

General API

### 📢 Seedream 5.0 Lite Now Available on KIE — Reasoning-Powered Image Generation

https://docs.kie.ai/market/seedream/5-lite-text-to-image

Dear developers and creators,

Seedream 5.0 Lite has landed on KIE. 🖼️ ByteDance's image model uses unified multimodal reasoning for generation and editing, understanding complex prompts and context and drawing on up-to-date knowledge for accurate visuals. It handles text-to-image and image editing at up to 3K resolution.

🌟 Key Features

- Prompt understanding — Deep understanding of complex prompts and context
- Consistency — Improved consistency across generation and editing
- Up-to-date knowledge — Accurate visuals grounded in current knowledge
- High resolution — Up to 3K

🚀 Get Started

- Text-to-Image — Create from a prompt
- Image Editing — Edit existing images
- Try it now: <https://kie.ai/seedream5-0-lite>

Turn complex ideas into accurate images with Seedream 5.0 Lite on KIE today. ✨

---

2026-02-11

General API

### 🚀 Suno API: Mashup Music — Blend Two Tracks Into Something New

https://docs.kie.ai/suno-api/generate-mashup

Dear developers and creators,

The Suno API now supports Mashup Music on KIE. 🎵 The Generate Mashup Music API blends two audio tracks into one new composition, and Custom Mode lets you bring your own lyrics, styles and titles.

✨ What's New

- Two-track blend — Provide 2 audio URLs and the tracks are combined
- Custom Mode — Your own lyrics, styles and titles
- Models — V4, V4.5 series and V5
- Fine-tuning — styleWeight, audioWeight and weirdnessConstraint

🚀 Get Started

- Input — uploadUrlList must contain exactly 2 publicly accessible audio URLs
- Explore it in the playground and start creating in minutes: <https://kie.ai/suno-api?model=ai-music-api%2Fmashup>

Update your integration today and mix up something new. ✨

---

2026-02-11

General API

### 📢 Kling 3.0 Now Available on KIE — Multi-Shot Stories With Native Audio

https://docs.kie.ai/market/kling/kling-3-0

Dear developers and creators,

Kling 3.0 has landed on KIE. 🎬 Kling AI's video generation model creates high-quality videos from text and images, with multi-shot storytelling, native audio and cinematic control for clips up to 15 seconds.

🌟 Key Features

- Multi-shot storytelling — Build scenes across multiple shots
- Native audio — Audio generated with the video
- Cinematic control — Directed camera and motion for videos up to 15 seconds

🚀 Get Started

- Text-to-Video — Generate from a prompt
- Image-to-Video — Animate a source image
- Try it now: <https://kie.ai/kling-3-0>

Tell your next story with Kling 3.0 on KIE today. ✨

---

2026-02-10

General API

### ⚠️ Grok Imagine Video: Default Resolution Upgraded to 720p

https://docs.kie.ai/market/grok-imagine/text-to-video

Dear developers and creators,

Grok text-to-video and image-to-video now default to a higher resolution on KIE. ⚠️ When resolution is not specified, output is now 720p instead of 480p.

⚠️ What Changed

- Default resolution — Upgraded from 480p to 720p
- Scope — Applies to text-to-video and image-to-video

💡 What to Do

- Default output — Leave resolution unset to get 720p
- Text-to-video docs: <https://docs.kie.ai/market/grok-imagine/text-to-video>
- Image-to-video docs: <https://docs.kie.ai/market/grok-imagine/image-to-video>

Requests without a resolution setting now return 720p output.

---

2026-01-30

General API

### 🚀 Grok Imagine Video Now Supports 10-Second Generation on KIE — More Room per Scene

https://docs.kie.ai/market/grok-imagine/image-to-video

Dear developers and creators,

Grok Imagine image-to-video and text-to-video now support 10-second videos on KIE. ⚡ Longer clips keep strong prompt adherence and smooth, coherent visuals, giving every scene more room to unfold.

✨ What's New

- 10-second videos — Available alongside 6-second
- Both modes — Image-to-video and text-to-video
- Quality — Strong prompt adherence and smooth, coherent visuals

🚀 Get Started

- Duration — Choose 6 or 10 seconds per request
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/grok-imagine?model=grok-imagine%2Fimage-to-video>

Update your integration today and let your scenes run longer. ✨

---

2026-01-30

General API

### 🚀 ElevenLabs Now Supports More Community and Premium Voices on KIE — Find Your Voice

https://docs.kie.ai/market/elevenlabs/text-to-dialogue-v3

Dear developers and creators,

ElevenLabs voice models now support more community and premium voice IDs on KIE. 🎙️ Broader coverage of tones, styles, genders and character types makes the right voice for your project easier to find, on the models you already use.

✨ What's New

- More voices — Additional community and premium voices
- Wider range — Broader coverage of tones, styles, genders and character types
- Supported models — Text-to-Dialogue V3, Text-to-Speech Turbo V2.5, Text-to-Speech Multilingual V2

🚀 Get Started

- Preview — Compare voices in the playground
- Switch — Set the voiceId in your API request; no other changes needed
- Text-to-Dialogue V3: <https://kie.ai/elevenlabs/text-to-dialogue-v3>
- Text-to-Speech: <https://kie.ai/elevenlabs-tts?model=elevenlabs%2Ftext-to-speech-turbo-2-5>

Update your integration today and give every line the perfect voice. ✨

---

2026-01-30

General API

### 🚀 Veo 3.1 Extend Now Supports Quality Mode on KIE — Longer Clips, Higher Fidelity

https://docs.kie.ai/veo3-api/extend-video

Dear developers and creators,

Veo 3.1 Extend now supports quality mode on KIE. ⚡ Extended clips gain higher visual fidelity and motion consistency, so continuations hold up next to the original. This post also announced Midjourney's upgrade to Niji 7; please note that Midjourney is no longer available on KIE.

✨ Veo 3.1 Extend Quality Mode

- Higher fidelity — Better visual fidelity and motion consistency for extended clips
- Source task — Requires a valid original Veo 3.1 generation task
- Limit — Videos at 1080p or higher cannot be extended

⚠️ Midjourney Niji 7

- No longer available — Midjourney is no longer available on KIE
- At launch — Cleaner linework, richer color, better character consistency and detail across text-to-image, image-to-image and image-to-video

🚀 Get Started

- Explore Veo 3.1 Extend in the playground and update your pipeline in minutes: <https://kie.ai/veo-3-1?model=veo%2Fextend>

Update your integration today and extend your clips in quality mode. ✨

---

2026-01-28

General API

### 🚀 Seedance 1.5 Pro Now Supports 1080p on KIE — Full HD, Sharper Visuals

https://docs.kie.ai/market/bytedance/seedance-1-5-pro

Dear developers and creators,

Seedance 1.5 Pro now supports 1080p video output on KIE. ⚡ Full HD output brings sharper visuals, while 480p and 720p remain available when you want faster generation or a speed-quality balance.

✨ What's New

- 1080p Full HD — Sharper visuals
- 480p and 720p — Still available for faster generation or a speed-quality balance

🚀 Get Started

- Resolution — Set resolution to 1080p
- Docs — <https://docs.kie.ai/market/bytedance/seedance-1-5-pro>
- Explore it in the playground and update your pipeline in minutes: <https://kie.ai/seedance-1-5-pro>

Update your integration today and bring your Seedance 1.5 Pro videos to Full HD. ✨

---

2026-01-18

General API

### 📢 ElevenLabs Text-to-Dialogue V3 Now Available on KIE — Voice Every Character

https://docs.kie.ai/market/elevenlabs/text-to-dialogue-v3

Dear developers and creators,

ElevenLabs Text-to-Dialogue V3 has landed on KIE. 🎙️ ElevenLabs' expressive dialogue model turns structured scripts into natural, multi-speaker conversations with the pacing, emotion and delivery of a real performance. Available through the KIE API with audio output, it is built for storytelling, podcasts, games and interactive content.

🌟 Key Features

- Script to speech — Turns structured dialogue text into natural, expressive audio
- Multi-speaker conversations — Several voices with natural pacing in one track
- Audio tags — Control emotion, tone and delivery style
- Multilingual voices — High-quality voice generation across languages

🚀 Get Started

- Text-to-Dialogue — Send structured dialogue text, receive audio
- Try it now: <https://kie.ai/elevenlabs/text-to-dialogue-v3>

Give your characters a voice with ElevenLabs on KIE today. ✨

---

2026-01-16

General API

### 🚀 Veo 3.1 Now Supports 4K on KIE — Landscape and Vertical Alike

https://docs.kie.ai/veo3-api/get-veo-3-4k-video

Dear developers and creators,

Veo 3.1 now supports 4K output on KIE. 🎬 Your videos can render at 4K in both 16:9 landscape and 9:16 vertical, so one pipeline serves widescreen and mobile-first content at full detail. Reference-to-Video also gains vertical output in Veo 3.1 Fast mode.

✨ What's New

- 4K resolution — Available for both 16:9 and 9:16 videos
- Vertical references — REFERENCE_2_VIDEO now supports 9:16 as well as 16:9, in Veo 3.1 Fast mode

🚀 Get Started

- 4K request — Request 4K with a POST call
- Callbacks — Supported and recommended for production workflows
- Read the 4K docs and start rendering in minutes: <https://docs.kie.ai/veo3-api/get-veo-3-4k-video>

Update your integration today and ship your sharpest Veo videos yet. ✨

---

2026-01-08

General API

### 🚀 Grok Imagine Now Supports Aspect Ratios on KIE — Frame Every Shot Your Way

https://docs.kie.ai/market/grok-imagine/text-to-video

Dear developers and creators,

Grok Imagine now supports aspect ratio selection on KIE. ⚡ Text-to-Image and Text-to-Video requests can set the final framing up front, from square posts to vertical stories and widescreen scenes.

✨ What's New

- Aspect ratio control — Available for Text-to-Image and Text-to-Video
- Five ratios — 2:3, 3:2, 1:1, 9:16 and 16:9

🚀 Get Started

- Set the ratio — Pass it in your request, for example "16:9" or "9:16"
- Try it now: <https://kie.ai/grok-imagine?model=grok-imagine%2Ftext-to-video>

Update your integration today and get the framing right on the first render. ✨

---

2026-01-05

General API

### 📢 Grok Imagine Image-to-Image Now Available on KIE — Restyle Any Image

https://docs.kie.ai/market/grok-imagine/image-to-image

Dear developers and creators,

Grok Imagine Image-to-Image has landed on KIE. 🖼️ xAI's Grok Imagine takes an existing image and refines, restyles or enhances it from a simple prompt, while keeping the structure of the original intact. Available through the KIE API with 2 images per request, it is a clean fit for creative and design workflows.

🌟 Key Features

- Prompt-driven editing — Refine, restyle and enhance existing images
- Structure preserved — Strong prompt adherence while preserving image structure
- Clean results — Output ready for creative and design workflows
- Two per request — Each request returns 2 images

🚀 Get Started

- Image to Image (I2I) — Send an image plus a prompt describing the change
- Try it now: <https://kie.ai/grok-imagine?model=grok-imagine%2Fimage-to-image>

Turn your existing images into something new with Grok Imagine on KIE today. ✨

---

2026-01-05

General API

### 📢 Kling 2.6 Motion Control Now Available on KIE — Real Motion, Any Character

https://docs.kie.ai/market/kling/motion-control

Dear developers and creators,

Kling 2.6 Motion Control has landed on KIE. 🎬 Kuaishou's performance-driven model takes the motion, gestures and expressions from a real reference video and transfers them onto your character image, with stable timing and strong realism. Available through the KIE API, it is built for character animation, storytelling and cinematic motion control.

🌟 Key Features

- Performance transfer — Motion, gestures and expressions move from a reference video to a character image
- Stable and realistic — Steady timing with strong realism in the result
- Built for storytelling — Suited to character animation, narrative scenes and cinematic motion control

🚀 Get Started

- Video to Video (Motion Control) — Provide a reference video and a character image
- Try it now: <https://kie.ai/kling-2.6-motion-control>

Put real performances on your characters with Kling 2.6 on KIE today. ✨

---

2025-12-29

General API

### 📢 GPT Image 1.5 Now Available on KIE — Sharper Text, Precise Edits

https://docs.kie.ai/market/gpt-image/1-5-text-to-image

Dear developers and creators,

GPT Image 1.5 has landed on KIE. 🖼️ OpenAI's image model follows your prompt closely and renders text more cleanly, whether you are creating from scratch or transforming an existing image with high accuracy. Available through the KIE API in Text-to-Image and Image-to-Image modes, it suits design, marketing, product visuals and creative work.

🌟 Key Features

- Strong prompt adherence — Results stay close to what you describe
- Improved text rendering — Clearer lettering inside generated images
- Accurate transformations — Edit existing images with high accuracy
- Versatile output — Suited to design, marketing, product visuals and creative work

🚀 Get Started

- Text to Image (T2I) — Create images from a prompt
- Image to Image (I2I) — Transform an existing image
- Try it now: <https://kie.ai/gpt-image-1.5>

Start creating with GPT Image 1.5 on KIE today. ✨

---

2025-12-25

General API

### 📢 Seedance 1.5 Pro Now Available on KIE — Cinema-Grade Clips With Sound

https://docs.kie.ai/market/bytedance/seedance-1-5-pro

Dear developers and creators,

Seedance 1.5 Pro has landed on KIE. 🎬 ByteDance's audio-video model creates cinema-grade short clips with synchronized audio, multilingual dialogue and precise camera control in a single generation. Available through the KIE API in Text-to-Video and Image-to-Video, with audio optional per request and multiple output resolutions.

🌟 Key Features

- Synchronized audio — Short videos with or without matching sound
- Multilingual dialogue — Characters speak in multiple languages
- Camera control — Precise cinematic camera moves
- Flexible resolution — Multiple output resolutions to choose from

🚀 Get Started

- Text to Video (T2V) — Generate from a prompt
- Image to Video (I2V) — Animate a starting image
- Audio toggle — Turn audio on or off per request
- Try it now: <https://kie.ai/seedance-1-5-pro>

Bring cinema-grade sound and motion to your projects with Seedance 1.5 Pro on KIE today. ✨

---

2025-12-18

General API

### 📢 Wan 2.6 Now Available on KIE — Multi-Shot Cinematic Video

https://docs.kie.ai/market/wan/2-6-text-to-video

Dear developers and creators,

Wan 2.6 has landed on KIE. 🎬 Alibaba's video model tells a story across multiple shots, keeping characters consistent from scene to scene, with native audio synchronization and improved motion logic over previous versions. Available through the Wan 2.6 API in text, image and reference-guided video modes, it outputs 1080p clips up to 15 seconds.

🌟 Key Features

- Multi-shot 1080p — Cinematic sequences across several shots
- Up to 15 seconds — Longer clips per generation
- Character consistency — Stable characters across scenes
- Native audio — Synchronized sound built in
- Better motion — Improved motion logic over previous versions

🚀 Get Started

- Text to Video (T2V) — Generate from a prompt
- Image to Video (I2V) — Animate a starting image
- Video to Video — Reference-guided generation
- Try it now: <https://kie.ai/wan-2-6>

Start directing multi-shot stories with Wan 2.6 on KIE today. ✨

---

2025-12-05

General API

### 📢 Seedream 4.5, Kling 2.6 and Z-Image Now Available on KIE — Three New Models

https://docs.kie.ai/market/seedream/4-5-text-to-image

Dear developers and creators,

Three new models have landed on KIE. 🖼️ Seedream 4.5 and Z-Image raise the bar for image generation, while Kling 2.6 brings video with synchronized speech and sound. All three are available through the KIE API.

✨ Seedream 4.5

- 4K generation — ByteDance's image model outputs at up to 4K
- Precise editing — Accurate edits to existing images
- Multi-image consistency — Consistent output across multiple images

✨ Kling 2.6

- Video with sound — Kling AI's model generates synchronized video, speech, ambient sound and sound effects
- Text or image input — Start from a prompt or an image

✨ Z-Image

- Photorealism — Tongyi-MAI's model produces photorealistic output
- Turbo mode — Fast generation when speed matters
- Bilingual text — Accurate bilingual text rendering

🚀 Get Started

- Seedream 4.5 — Try it in the playground: <https://kie.ai/seedream-4-5>
- Kling 2.6 — Try it in the playground: <https://kie.ai/kling-2-6>
- Z-Image — Try it in the playground: <https://kie.ai/z-image>

Pick the right model for every shot and start building on KIE today. ✨

---

2025-11-28

General API

### 📢 Flux-2 and Wan 2.2 Animate Replace Now Available on KIE — Plus Suno V4.5 All

https://docs.kie.ai/market/flux2/pro-image-to-image

Dear developers and creators,

Two new models have landed on KIE, alongside a Suno upgrade and a Nano Banana Pro change. 🖼️ Flux-2 brings realistic, reference-driven image generation, Wan 2.2 Animate Replace brings characters to life on video, and Suno V4.5 All takes over from V3.5.

✨ Flux-2

- Realistic detail — Black Forest Labs' model with precise text rendering
- Multi-reference consistency — Up to 8 reference images

✨ Wan 2.2 Animate Replace

- Animate — Bring a static character to life, from Alibaba Tongyi Lab
- Replace — Swap a character in an existing video

✨ Suno V4.5 All

- Replaces V3.5 — Smarter prompts, faster generation, music up to 8 minutes
- No changes needed — V3.5 requests keep working, or set the model parameter to "V4_5ALL"

✨ Nano Banana Pro

- Uploads — Reference image upload limit set to 30MB

🚀 Get Started

- Flux-2 — Try it in the playground: <https://kie.ai/flux-2?model=flux-2%2Fpro-image-to-image>
- Wan 2.2 Animate Replace — Try it in the playground: <https://kie.ai/wan-animate?model=wan%2F2-2-animate-replace>
- Suno V4.5 All — Read the docs: <https://docs.kie.ai/suno-api/generate-music>

Explore the new lineup and start building on KIE today. ✨

---

2025-11-21

General API

### 📢 Nano Banana Pro and Wan 2.2 Animate Now Available on KIE — Images Meet Motion

https://docs.kie.ai/market/google/pro-image-to-image

Dear developers and creators,

Two new models have landed on KIE. 🖼️ Google DeepMind's Nano Banana Pro delivers clearer, more consistent images with better text, and Wan 2.2 Animate turns characters into realistic video with motion, expression and lighting. Both are available through the KIE API.

✨ Nano Banana Pro

- Sharper output — Clearer 2K images with 4K scaling
- Better text — Improved text rendering
- Character consistency — Better consistency across images

✨ Wan 2.2 Animate

- Animation mode — Animate a static image
- Replacement mode — Place a character into an existing clip
- Realistic video — Lifelike motion, expression and lighting

🚀 Get Started

- Nano Banana Pro — Try it in the playground: <https://kie.ai/nano-banana-pro>
- Wan 2.2 Animate — Try it in the playground: <https://kie.ai/wan-animate>

Create sharper images and livelier characters on KIE today. ✨

---

2025-11-11

General API

### 📢 Grok Imagine Now Available on KIE — Images and Videos With Sound

https://docs.kie.ai/market/grok-imagine/text-to-video

Dear developers and creators,

Grok Imagine has landed on KIE. 🎬 xAI's multimodal model turns text or images into short cinematic videos with smooth motion and synchronized audio, and creates images from text too. Available through the KIE API, it covers text-to-video, text-to-image, image-to-video and video upscaling in one family.

🌟 Key Features

- Text to Video — Short cinematic clips from a prompt
- Text to Image — Images from a prompt
- Image to Video — Three styles: fun, normal and spicy
- Upscale — Enhance an existing video using a KIE task ID

🚀 Get Started

- Pick a mode — Text to video, text to image, image to video or upscale
- Try it now: <https://kie.ai/grok-imagine?model=grok-imagine%2Ftext-to-video>

Bring your ideas to life with Grok Imagine on KIE today. ✨

---

2025-11-07

General API

### 📢 Seedance 1.0 Pro Fast and Hailuo 2.3 Now Available on KIE — Faster, Richer Video

https://docs.kie.ai/market/bytedance/v1-pro-fast-image-to-video

Dear developers and creators,

Two video models have landed on KIE. 🎬 Seedance 1.0 Pro Fast renders three times faster than Seedance 1.0 Pro, and MiniMax's Hailuo 2.3 brings realistic motion and expressive characters with cinematic quality. Both are available through the KIE API.

✨ Seedance 1.0 Pro Fast

- 3x faster — Rendering speed over Seedance 1.0 Pro
- Stable 1080p — Consistent high-resolution output

✨ Hailuo 2.3

- Cinematic realism — Realistic motion and expressive characters
- Two modes, two versions — Text-to-Video and Image-to-Video, in Pro and Standard
- Note — 10s 1080P is currently unavailable for Pro and Standard

🚀 Get Started

- Seedance 1.0 Pro Fast — Try it in the playground: <https://kie.ai/seedance-1-0-pro-fast>
- Hailuo 2.3 — Try it in the playground: <https://kie.ai/hailuo-2-3>

Speed up your video pipeline with both models on KIE today. ✨

---

2025-10-31

General API

### 🚀 Suno API: Get Persona and Replace Section — Consistent Voice, Precise Edits

https://docs.kie.ai/suno-api/generate-persona

Dear developers and creators,

The Suno API now supports Get Persona and Replace Section. ⚡ Keep a consistent tone and style across tracks, and fix just the part of a song you want without recreating the whole thing.

✨ What's New

- Get Persona — Pass a taskId to generate a personaId
- Consistent style — Reuse the personaId with customMode: true to keep the same tone and style
- Replace Section — Regenerate a specific segment of a song by time range
- Targeted edits — Fine-tune verses, hooks or instrumentals without recreating the whole track

🚀 Get Started

- Get Persona — Read the docs and start building: <https://docs.kie.ai/suno-api/generate-persona>
- Replace Section — Read the docs and start editing: <https://docs.kie.ai/suno-api/replace-section>

Update your integration today and shape every track the way you hear it. ✨

---

2025-10-24

General API

### 🚀 Suno V5 Now Supports MIDI on KIE — Plus 9:16 for Veo 3.1 Extend

https://docs.kie.ai/suno-api/generate-midi

Dear developers and creators,

Suno V5 now supports MIDI generation on KIE. ⚡ Turn your tracks into MIDI straight from the API, and extend vertical videos too: Veo 3.1 Extend now handles 9:16.

✨ What's New

- MIDI for Suno V5 — Generate MIDI via API
- Separate Vocals first — MIDI requires running the track through Separate Vocals
- Vertical Extend — Veo 3.1 Extend now supports 9:16 videos

🚀 Get Started

- MIDI workflow — Run Separate Vocals, then request the MIDI file from the new endpoint
- Generate MIDI — Read the docs: <https://docs.kie.ai/suno-api/generate-midi>
- Separate Vocals — Read the docs: <https://docs.kie.ai/suno-api/separate-vocals>
- Veo 3.1 Extend — Read the docs: <https://docs.kie.ai/veo3-api/extend-video>

Update your integration today and take your music and video further. ✨

---

2025-10-17

General API

### 🚀 Veo 3.1 Now Supports Reference-to-Video on KIE — Plus Longer Extend

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

Veo 3.1 now supports Reference-to-Video and longer extensions on KIE. 🎬 Guide a video with up to 3 reference images, and extend clips up to 20 times for a maximum of 141 seconds. This update also brought 15-second and storyboard options to Sora 2, which has since been retired from KIE.

✨ What's New

- Reference to Video — Up to 3 reference images per video
- generationType parameter — TEXT_2_VIDEO, FIRST_AND_LAST_FRAMES_2_VIDEO, REFERENCE_2_VIDEO
- Reference limits — REFERENCE_2_VIDEO supports Veo 3.1 Fast, 16:9 and 720P only
- Longer Extend — Up to 20 times, maximum 141 seconds

⚠️ What Changed

- Sora 2 — The 15-second option and Sora 2 Pro Storyboard (up to 25 seconds with per-scene durations) shipped here; Sora 2 is no longer in the KIE catalog

🚀 Get Started

- Existing requests — Image-count requests keep working; Reference to Video needs generationType
- Veo 3.1 — Read the docs: <https://docs.kie.ai/veo3-api/generate-veo-3-video#body-generation-type>
- Extend — Read the docs: <https://docs.kie.ai/veo3-api/extend-video>
- Sora 2 Pro Storyboard (original page): <https://kie.ai/sora-2?model=sora-2-pro-storyboard>

Update your integration today and direct Veo 3.1 with your own references. ✨

---

2025-10-16

General API

### 🚀 Veo Upgraded to 3.1 on KIE — Seamless, No Code Changes

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

Veo has been upgraded to 3.1 on KIE. 🔄 It is a seamless upgrade: if you already use Veo, you are on the latest version and your existing requests work exactly as before. It also adds frame to video, so you can shape a clip from its first and last frames.

✨ What's New

- No parameter changes — Existing requests work as before
- Frame to video — Generate from 2 images, the first and last frames

🚀 Get Started

- Frame to video — Pass first and last frame images
- Try it now: <https://kie.ai/veo-3-1>

Keep creating with Veo 3.1 on KIE, no migration required. ✨

---

2025-10-04

General API

### 🚀 Nano Banana Now Supports Native Aspect Ratios on KIE — No Reframe Delay

https://docs.kie.ai/market/google/nano-banana

Dear developers and creators,

Nano Banana now supports the aspect ratio parameter natively on KIE. 🖼️ This is official built-in support that replaces the previous third-party reframe method, so images come out in the shape you need with no reframe delay.

✨ What's New

- Ten ratios — 1:1, 9:16, 16:9, 3:4, 4:3, 3:2, 2:3, 5:4, 4:5 and 21:9
- Native support — Replaces the previous third-party reframe method

🚀 Get Started

- Set the ratio — Use the aspect ratio parameter in your request
- Updated references — The playground and docs reflect the change
- Try it now: <https://kie.ai/nano-banana>

Update your integration today and get every format right the first time. ✨

---

2025-09-29

General API

### 🚀 Auto Top-Up Now Live on KIE — Keep Your Tasks Running

Dear developers and creators,

Auto Top-Up is now live on KIE. ⚡ Your account recharges automatically when the balance runs low, which keeps important tasks from stopping for lack of balance.

✨ What's New

- Automatic recharge — Triggers when your balance falls below a threshold you set
- Uninterrupted work — Keeps important tasks from stopping for lack of balance

🚀 Get Started

- Card payment — Complete a one-time card payment first
- Enable it — Turn on Auto Top-Up and set the trigger threshold

Set it once and keep building without interruptions. ✨

---

2025-08-21

Suno API

### 🚀 Suno API: Add Vocals and Add Instrumental — Build Full Tracks From One Part

https://docs.kie.ai/suno-api/add-vocals

Dear developers and creators,

The Suno API now supports Add Vocals and Add Instrumental. 🎵 Start from a single part and build a full track: put AI vocals and lyrics on an instrumental, or wrap a vocal stem in a complete backing track.

✨ What's New

- Add Vocals — Generate AI vocals and lyrics on top of an instrumental track
- For songwriters — Suited to topline creation, lyric testing and collaborative songwriting
- Add Instrumental — Upload a vocal stem or melody and generate a full backing track
- For singers — Suited to vocal-first workflows

🚀 Get Started

- Endpoints — /generate/add-vocals and /generate/add-instrumental
- Options — Both support tags, style weights and async callbacks
- Read the docs and start building in minutes: <https://docs.kie.ai/suno-api/add-vocals>

Turn your next idea into a finished song today. ✨

---

2025-08-15

Mj API

### ⚠️ Midjourney Video Batch and HD Options No Longer Available on KIE

https://api.kie.ai/api/v1/mj/generate

Dear developers and creators,

Midjourney video batch size and HD options are no longer available on KIE. ⚠️ Midjourney has been removed from the KIE catalog, and this note is kept for reference.

⚠️ What Changed

- Midjourney removed — Midjourney is no longer in the KIE catalog
- videoBatchSize — Generated 1, 2 or 4 videos per request
- HD video — taskType mj_video_hd, also in batches of 1, 2 or 4

💡 What to Do

- Move workloads — Replace calls to /api/v1/mj/generate with a video model currently available on KIE
- Original docs — <https://docs.kie.ai/mj-api/generate-mj-image>

Thank you to everyone who built with Midjourney on KIE.

---

2025-08-14

Suno API

### 🚀 Suno Custom Mode Now Supports New Advanced Options on KIE — Finer Control

https://docs.kie.ai/suno-api/generate-music

Dear developers and creators,

Suno Custom Mode now supports updated Advanced Options on KIE. 🎵 Steer vocals, exclusions and style balance with new controls. This note covers the previous Suno API (/api/v1/generate); new integrations should use createTask.

✨ What's New

- All models — negativeTags and vocalGender
- V4.5 and V4.5+ only — styleWeight, weirdnessConstraint and audioWeight
- audioWeight — Applies to cover and extend only

🚀 Get Started

- Previous version — Read the docs: <https://docs.kie.ai/old-model/suno-api/generate-music>
- New integrations — Start with the current createTask docs: <https://docs.kie.ai/suno-api/generate-music>

Update your integration today and fine-tune every track. ✨

---

2025-08-14

General API

### ⚠️ Luma Modify and Reframe No Longer Available on KIE

Dear developers and creators,

Luma's Modify and Reframe endpoints are no longer available on KIE. ⚠️ Luma has been removed from the KIE catalog, and this note is kept for reference.

⚠️ What Changed

- Luma removed — Luma is no longer in the KIE catalog
- Modify — Edited videos up to 10 seconds, similar to Runway Aleph
- Reframe — Changed the aspect ratio of an existing video; at release, Veo 3's 9:16 output used it

💡 What to Do

- Move workloads — Switch editing and reframing to a video model currently available on KIE
- Original pages — <https://kie.ai/luma-dream-machine/modify> and <https://kie.ai/luma-dream-machine/ray-2-flash-reframe>

Thank you to everyone who built with Luma on KIE.

---

2025-08-12

Mj API

### ⚠️ Midjourney Video Extend No Longer Available on KIE

https://api.kie.ai/api/v1/mj/generateVideoExtend

Dear developers and creators,

Midjourney Video Extend is no longer available on KIE. ⚠️ Midjourney has been removed from the KIE catalog, and this note is kept for reference.

⚠️ What Changed

- Midjourney removed — Midjourney is no longer in the KIE catalog
- Video Extend — Extended Midjourney videos through /api/v1/mj/generateVideoExtend

💡 What to Do

- Move workloads — Switch video extension to a video model currently available on KIE
- Original docs — <https://docs.kie.ai/mj-api/extend-mj-video>

Thank you to everyone who built with Midjourney on KIE.

---

2025-08-08

Runway API

### 📢 Runway Aleph Now Available on KIE — Edit Video With a Prompt

https://docs.kie.ai/runway-api/generate-aleph-video

Dear developers and creators,

Runway Aleph has landed on KIE. 🎬 Runway's in-context model edits existing footage from a text prompt: add or remove objects, relight a scene, change the look or find a new camera angle, all while keeping the source motion and timing. It is live for all accounts through the KIE API.

🌟 Key Features

- Object edits — Add or remove objects
- Relight and restyle — Change lighting, style or look
- New viewpoints — Generate new camera angles
- Non-destructive — Edits keep the original pacing intact

🚀 Get Started

- Endpoint — /api/v1/aleph/generate
- Best results — Use high-quality, uncluttered source footage and iterate with shorter clips
- Read the docs and start editing in minutes: <https://docs.kie.ai/runway-api/generate-aleph-video>

Reshape your footage with Runway Aleph on KIE today. ✨

---

2025-08-06

Mj API

### ⚠️ Midjourney Style and Omni Reference No Longer Available on KIE

https://api.kie.ai/api/v1/mj/generate

Dear developers and creators,

Midjourney Style Reference and Omni Reference are no longer available on KIE. ⚠️ Midjourney has been removed from the KIE catalog, and this note is kept for reference.

⚠️ What Changed

- Midjourney removed — Midjourney is no longer in the KIE catalog
- Style Reference — Applied the visual look of a reference image to new renders
- Omni Reference — Kept specific characters or objects consistent across prompts

💡 What to Do

- Move workloads — Switch reference-driven image work to an image model currently available on KIE
- Original docs — <https://docs.kie.ai/mj-api/quickstart>

Thank you to everyone who built with Midjourney on KIE.

---

2025-08-04

Veo 3 API

### ⚠️ Veo 3.1 API: enableFallback Parameter Deprecated

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

The enableFallback parameter of the Veo 3.1 API is now deprecated. ⚠️ Content review is now optimized automatically, so manual fallback is no longer needed.

⚠️ What Changed

- /api/v1/veo/generate — enableFallback is deprecated
- /api/v1/jobs/createTask — enable_fallback is deprecated too

💡 What to Do

- Clean up requests — Remove enableFallback or enable_fallback from your request body
- Docs — <https://docs.kie.ai/veo3-api/generate-veo-3-video>
- Previous version docs — <https://docs.kie.ai/old-model/veo3-api/generate-veo-3-video>

No other changes are needed on your side.

---

2025-07-21

Suno API

### 🚀 Suno API: V4.5+ Now Available — One Parameter to Upgrade Your Tracks

https://docs.kie.ai/suno-api/generate-music

Dear developers and creators,

Suno V4.5+ is now available through the Suno API. 🎵 Switching takes a single parameter: set the model to "V4_5PLUS" and your generate requests run on the new model.

🌟 Key Features

- New model value — "V4_5PLUS"
- Official naming in logs — V4.5+ appears as "chirp-bluejay", the official model name returned by the system

🚀 Get Started

- Generate request — Set the model parameter to "V4_5PLUS"
- Read the docs and start generating in minutes: <https://docs.kie.ai/suno-api/generate-music>

Try Suno V4.5+ on your next track. ✨

---

2025-07-15

Veo 3 API

### 🚀 Veo 3.1 Now Supports Duration Control on KIE — 4, 6 or 8 Seconds

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

Veo 3.1 now sets video length with the duration parameter on KIE. 🎬 With native 9:16 generation, the earlier reframe-based length behavior no longer applies: pick the length you need and get exactly that.

✨ What's New

- duration — 4, 6 or 8 seconds (default 8)
- Reference limit — REFERENCE_2_VIDEO supports 8 seconds only
- Native formats — 16:9 and 9:16, both with 1080P and 4K

🚀 Get Started

- Set the length — Add duration to your request
- Read the docs and start generating in minutes: <https://docs.kie.ai/veo3-api/generate-veo-3-video>

Update your integration today and time every clip your way. ✨

---

2025-07-15

Veo 3 API

### 🚀 Veo 3.1 Now Supports Native 9:16 on KIE — No Reframing Step

https://docs.kie.ai/veo3-api/generate-veo-3-video

Dear developers and creators,

Veo 3.1 now generates 16:9 and 9:16 video natively on KIE. 🎬 Vertical output no longer relies on a separate reframing step, so mobile-first videos come straight from the model in 1080P or 4K.

✨ What's New

- Native formats — 16:9 and 9:16 output
- Auto aspect ratio — Center-crops based on whether your image is closer to 16:9 or 9:16
- High resolution — 1080P and 4K in both formats

🚀 Get Started

- Production control — Set aspect_ratio explicitly rather than Auto
- Read the docs and start generating in minutes: <https://docs.kie.ai/veo3-api/generate-veo-3-video>

Update your integration today and go vertical with Veo 3.1. ✨
