# Show HN: AI search for every photo and every frame of video on macOS

Hacker News, 2026-10-04. Posted by allenleee. 184 points and 74 comments at the time of capture.

Link in the post: <https://github.com/allenv0/SCM>

## Author's comments

*Archive note: only the author's own comments are kept, in chronological order. Replies shorter than eight words are omitted. A question is quoted when the comment replies to one, long questions are cut. Other people's names are omitted.*

### 1

> Since this is for the mac you really should be using apple's vision framework for OCR. It smokes tesseract in both speed and accuracy.
>
> Edit: I'm curious which LLM was used to generate the code. I fed the title of your post to claude/deepseek/qwen/codex asking to recommend a stack for this project, expecting to frown thinking that they still recommend […]

Hey author here! :) Great point.

You're totally right. Apple Vision is generally way faster and more accurate on Apple Silicon. Pure Mac-only, I'd use it. (also smaller)

Main reason I went Tesseract: I want SCM to stay portable easily. It's ARM Mac for now, but the inference layer is all JS end-to-end — Transformers.js + ONNX for CLIP/SigLIP + Whisper, Tesseract.js WASM for OCR, all in plain Node workers.

A bit of background: I'm actually an iOS/macOS dev and I really love SwiftUI and AppKit — I just wanted v1 to stay portable by construction. Exploring a native Swift + MLX v2 track separately for speed.

### 2

> This is so cool! it could be really beneficial for editors
>
> isnt it expensive tho?

Thank you :) It's 100% free and open source!

### 3

> How well do you think this would work on stock photography on m1 mac with 32GB ram? For example I'd like to be able to search a folder of ~2k photos for houses with palm trees. Or find photos of kitchens, or find photos of desert southwest landscapes.

YES! I can confirm it works perfectly on M1/M2/M3 machines (16g/64g).

### 4

> If you look at the apple photos db you'll see that there is a bunch of cached pre-analysis you can leverage for items in apple photos.

thanks for this! will do some research on it

## Readers' comments

*Archive note: a selection made by a script. It takes top-level comments of at least 30 words in the order of the site, then comments of any level where people describe their own tests, up to a total of about 700 words. Names are omitted.*

### Reader 1

Since this is for the mac you really should be using apple's vision framework for OCR. It smokes tesseract in both speed and accuracy.

Edit: I'm curious which LLM was used to generate the code. I fed the title of your post to claude/deepseek/qwen/codex asking to recommend a stack for this project, expecting to frown thinking that they still recommend tesseract. However, I found that they all recommend apple's vision framework. In fact the latest model to recommend Tesseract is gpt-4.1.

### Reader 2

Slightly offtopic, but made me wonder.

Can you copyright things like this now that LLMs exist? I mean, up until now if a small startup has a great idea they will get bought out by big tech which will integrate (or kill) their tech. But now with LLMs can the likes of OpenAI just tell their model to make something that works similar to X (such as this project) and then get round copying laws and negate being behind the curve?

EDIT: switched to the correct spelling of copyright.

### Reader 3

Having built something similar with CLIP on an M1, frame sampling rate is the whole ballgame. One frame a second on 12k videos is days, keyframes only got me to an overnight run.

### Reader 4

possibly off-topic, but for anyone interested in this on a more cross-platform / holistic basis, Immich does this

(& by "this" I mean an approximate AI search for photos & videos - I can't account for the "every frame", nor for the comparative search quality)

### Reader 5

How well do you think this would work on stock photography on m1 mac with 32GB ram? For example I'd like to be able to search a folder of ~2k photos for houses with palm trees. Or find photos of kitchens, or find photos of desert southwest landscapes.

### Reader 6

There are some specific point to watch out for when implementing an on-device photo processing pipeline—points I encountered firsthand and that you might want to check.

EXIF Orientation: If you decode an image without applying the orientation information, the resulting embeddings will be calculated based on the rotated image. CLIP is surprisingly sensitive to this, and OCR generally fails to work on text rotated by 90 degrees.

### Reader 7

I like the entire premise, the one thing stopping me from trying this is not knowing the time scales that I will need to set my computer aside for the processing of large folders of video frames, or my photos library's videos, some 12,000 videos

### Reader 8

its a cool project, but I dont want to consume someones ai slop to discern whats true. if the human wrote the page in their own words, I would have considered using it.

otherwise, I can just make my own with my own ai. why consume someones slop when I can eat my own.

### Reader 9

> Since this is for the mac you really should be using apple's vision framework for OCR. It smokes tesseract in both speed and accuracy.
>
> Edit: I'm curious which LLM was used to generate the code. I fed the title of your post to claude/deepseek/qwen/codex asking to recommend a stack for this project, expecting to frown thinking that they still recommend […]

Mostly unrelated but fun thing I discovered earlier this year with Apple's vision - if you have text both correctly oriented and upside down in the same image, it likes to interpret the upside down text as a Cyrillic alphabet. I was trying to use it to read the text on camera lenses and it came up with all sorts of bizarre interpretations. If anyone's interested, I got around it by splitting the text at a point and unrolling it into a straight line before running OCR on it.
