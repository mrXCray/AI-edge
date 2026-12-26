# New open-source OpenAI Skydive alternative is just 30 MB, runs natively on Mac and Windows

![Dive Makeup acts as a read-only visual tutor by default.](../../../_media/divemakeup-press/tutor.png)

ⓘ GitHub - edited

Dive Makeup acts as a read-only visual tutor by default.

Dive Makeup is a new open-source Skydive alternative written entirely in Go. The roughly 30 MB app runs natively on macOS and Windows, starts as a read-only screen tutor and only takes control of your mouse and keyboard after you explicitly opt in.

[Anubhav Sharma](https://www.notebookcheck.net/Anubhav-Sharma_367.212978.0.html), Published 12/18/2026

[AI](https://www.notebookcheck.net/Topics.92152.0.html?tag=219) [Open Source](https://www.notebookcheck.net/Topics.92152.0.html?tag=255) [Software](https://www.notebookcheck.net/Topics.92152.0.html?tag=77)

[OpenAI's Skydive](https://www.notebookcheck.net/Skynet-Not-yet-OpenAI-s-Skydive-lets-ChatGPT-take-control-of-your-Mac.1479677.0.html) has been out for less than a week. Since then, open-source rivals have been popping up on GitHub almost daily. We already covered [Freefall](https://www.notebookcheck.net/OpenAI-s-Skydive-gets-an-open-source-rival-built-in-just-30-minutes.1481751.0.html), which was reportedly built in about 30 minutes. Now, another one has caught our eye. It's called Dive Makeup. Its main selling point is size. The whole app weighs in at roughly 30 MB.

Developer web-casa wrote Dive Makeup entirely in Go. There's no Electron or WebView shell either: the interface is drawn natively on the GPU. That's a big reason it stays so small. Additionally, it runs natively on macOS 14 and later, plus Windows 10 and 11. Linux support is still in preview. In contrast, Skydive launched only on Macs, inside the [ChatGPT](https://www.notebookcheck.net/ChatGPT-dots-can-email-people-for-you-When-they-skip-the-draft.1480499.0.html) app.

![](../../../_media/divemakeup-press/desktop.png)

ⓘ GitHub

You won't hand over your computer right away. By default, Dive Makeup acts as a read-only visual tutor. It watches your screen and draws live, click-through annotations on top of it. Control over your mouse and keyboard only unlocks when you opt in. Even then, write actions need your approval. Furthermore, capture pauses whenever a password manager, lock screen or OS sign-in prompt is in focus. Double-pressing Esc or simply touching your mouse revokes control instantly.

It's also bring-your-own-key. Supported options include [Qwen Omni Realtime](https://www.alibabacloud.com/help/en/model-studio/realtime) for voice, [Gemini](https://www.notebookcheck.net/Gemini-s-Nano-Banana-3-edits-photos-object-by-object-even-for-free.1472705.0.html), and OpenAI- or Anthropic-compatible planners. On top of that, a built-in MCP server lets Claude Desktop, Cursor and Codex use it as a tool. There are even offline practice workspaces that need no API key at all.

The project is still very early. It has fewer than 100 GitHub stars and just eight commits so far. Skydive, meanwhile, sits behind ChatGPT's $100 Pro plan, which caps use at up to five hours per week.

Dive Makeup is free under the Apache-2.0 license. You can grab it from the project's GitHub page [here](https://github.com/web-casa/divemakeup).

## Source(s)

[yeagoo on GitHub](https://github.com/web-casa/divemakeup)
