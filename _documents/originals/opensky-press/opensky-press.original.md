# Opensky launches as MIT-licensed open source alternative to OpenAI’s Skydive agent

FOSS Post.

Opensky is a desktop agent for macOS, Windows and Linux. You speak or type a request, and it turns that into clicks, scrolls and keystrokes in your apps. The code is MIT-licensed, and the project calls itself an open alternative to OpenAI’s Skydive.

The current version is 0.8.0. [Opensky on GitHub](https://github.com/saadkamal/opensky) has about 3.7K stars and 540 forks.

## What is actually open

The [license file in the repository](https://github.com/saadkamal/opensky/blob/main/LICENSE) is plain MIT, and the copyright belongs to Saad Kamal and Opensky contributors. It has no usage clauses and no field-of-use limits.

The model is a separate question. Opensky ships no weights of its own, so how open your setup is depends on what you connect it to. That could be a paid cloud API or a vision model running on your own machine.

## How it compares with Skydive

OpenAI began [rolling out Skydive on December 14](https://openai.com/index/meet-skydive) in the ChatGPT desktop app for macOS. It is open to Pro users outside the EEA, the UK and Switzerland, and to Business Premium users everywhere. OpenAI says a Windows version is coming later.

Opensky’s first listed release, 0.3.0, came out on GitHub the same day. Its README says Skydive is for “eligible Pro and Business plans.” OpenAI’s own page is narrower and names only the Business Premium tier.

The README is careful about speed. It says its latency tests measure a different task from OpenAI’s benchmark, so the numbers can’t show which app is faster.

![Opensky Launches As MIT-Licensed Open-Source Alternative To OpenAI’s Skydive Agent](https://fosspost.org/wp-content/uploads/2026/12/Opensky-Launches-As-MIT-Licensed-Open-Source-Alternative-To-OpenAIs-Skydive-Agent.jpeg)

## What it can do

Requests go into a floating bar that opens with Ctrl+Space. Simple commands such as open, click, scroll, type, press, screenshot and record run locally, with no model and no account.

For harder requests, Opensky sends a screenshot and your request to a model. A “show numbers” mode puts labels on the controls on screen, so you can say “click 2.” You can preview an action and approve or cancel it before it runs. You can also save short command sequences as reusable workflows, and Esc stops a task.

Tailremote’s [browser-based remote desktop](https://fosspost.org/tailremote-launches-as-an-open-source-zero-relay-browser-based-remote-desktop/) lets another person control a machine. Opensky lets a model do it.

### Supported models

- A ChatGPT subscription, through OpenAI’s Codex CLI
- Gemini Live through Google AI Studio or OpenRouter, which streams audio and screen updates
- OpenAI API and Realtime, Google API, DeepSeek, Vercel AI Gateway, OpenRouter and TrustedRouter
- Any OpenAI-compatible endpoint (a server that accepts the same request format as OpenAI’s API) that handles images and tool calls
- Local options: Ollama, MonstarX Studio and MiniCPM Live

The Ollama example uses qwen3-vl:2b-instruct, a small vision model, meaning a model that reads images as well as text. MiniCPM Live can answer questions but can’t click or type.

Voice input uses either the cloud model’s own audio handling or Whisper, OpenAI’s open speech recognition model, running locally.

## What leaves your computer

You don’t need an Opensky account, and there is no private backend. That puts it closer to local-first projects such as [the Paperweight account clean-up app](https://fosspost.org/paperweight-debuts-as-open-source-local-first-app-to-clean-up-old-accounts/) than to a hosted ChatGPT feature.

Local Whisper keeps your audio on the device. Even so, whenever a model is needed, the provider you picked gets the transcript and screenshots.

The project’s [security document](https://github.com/saadkamal/opensky/blob/main/SECURITY.md) lists what each backend receives. Gemini Live keeps sharing the microphone and primary screen even when you’re silent, and it samples the screen up to once per second.

API keys are encrypted with Electron’s safeStorage. Custom instructions are stored in plain text in the user data folder, so secrets should stay out of them.

### The risks it lists

The security document is direct. Opensky can click and type in any app your user account can reach, and a model can follow malicious instructions hidden on a web page.

The operating system doesn’t force a confirmation step for sensitive actions. Stop cancels pending work, but it can’t undo a click or keystroke that has already reached an app.

## Installing and running it

There are builds for Apple Silicon Macs (signed and notarized), x64 Windows (signed) and x64 Linux as an AppImage or tarball. Linux needs some desktop tools installed first. Building from source takes Node.js 24 and npm.

On a Mac you have to grant Accessibility, Screen Recording and Microphone permissions. Paid APIs need your own key, and the ChatGPT route needs you signed in to Codex. The Ollama route needs a local vision model.

### Platform limits

On Windows, Opensky can’t control elevated (administrator) windows. GNOME on Wayland needs a desktop portal and your approval.

niri and Sway run in an experimental mode with keyboard commands, voice and model requests turned off. Hyprland works with one active display, and X11 relies on xdotool. The project also warns never to run Opensky as root on Linux.

If you want a computer-use agent without a Pro plan or a Mac, Opensky is worth trying, as long as you preview its actions and know what your chosen model provider receives.
