<p align="center">
  <img src="Resources/icon.png" width="112" height="112" alt="Flow Wisper icon">
</p>

<h1 align="center">Flow Wisper</h1>

<p align="center">
  <strong>Speak freely. Understand every call.</strong><br>
  Real-time captions, two-way voice interpreting, and structured AI meeting notes across Mac, Windows, Linux, and Android.
</p>

---

## Why Flow Wisper

Cross-language calls still break down in real time: existing caption tools either clutter the meeting with third-party recording bots, lag during technical discussions, or only work one way.

- **No call bots**: Captures device playback audio directly on your machine across Zoom, Google Meet, Microsoft Teams, Discord, WhatsApp desktop, and livestreams.
- **Two-way conversation**: Read live translated captions as others speak, then hold the talk key to translate your own voice back into the call.
- **Instant structure, zero cloud lock-in**: Builds live decisions, action items, glossaries, and topic summaries locally alongside raw transcripts and speaker labels.

---

## High-Level Architecture

<p align="center">
  <img src="Resources/hld.png" width="100%" alt="Flow Wisper High-Level Architecture">
</p>

- **Listen & Notes Pipeline**: System audio and optional room microphone audio pass through local Voice Activity Detection (VAD) and segmentation, local speaker diarization (WeSpeaker ResNet34-LM voiceprints), speech recognition, custom term fixes, and real-time translation to drive live captions and structured notes.
- **Simultaneous Voice Interpreting**: Holding the talk key captures your microphone, translates your reply, synthesizes natural speech, and routes audio back into any meeting app via a virtual microphone (BlackHole 2ch on Mac, VB-Cable on Windows, or Flow Wisper's native virtual microphone on Linux).
- **Local Vault & Encrypted Share**: Audio, transcripts, speaker voiceprints, and API keys (`0600` local permissions) stay on your device, with optional Markdown/Word/SRT export and end-to-end encrypted share links.

---

## Workflow

<p align="center">
  <img src="Resources/workflow.png" width="100%" alt="Flow Wisper 4-Step Workflow">
</p>

1. **Capture Audio** — Start listening during any call or video stream; turn on Room Mic if people are speaking in the same room.
2. **Live Captions** — View real-time transcription, translated subtitles, speaker labels, and auto-organized decisions and to-dos in an overlay hidden from screen sharing.
3. **Speak Back** — Hold the push-to-talk key (right `⌥` on Mac, right `Ctrl` on Windows) and speak naturally so callers hear your translated voice directly.
4. **Export & Share** — Jump back to exact audio timestamps from any decision, sync Markdown notes with frontmatter to local folders/Obsidian, or generate an encrypted link.

---

## Supported Platforms & Core Capabilities

| Platform | Requirements                       | Highlights                                                                                       |
| -------- | ---------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Mac**     | macOS 14.4+, Apple silicon / Intel | Native Swift app; Apple silicon runs on-device speech recognition without needing an API key     |
| **Windows** | Windows 10 (2004+), x64 / ARM64    | Native C# / .NET 10 WPF app; system WASAPI loopback capture and virtual mic routing              |
| **Linux**   | Ubuntu 22.04 / 24.04 desktop       | Native Python / GTK 3 app with built-in PulseAudio/PipeWire virtual microphone creation          |
| **Android** | Android 10+                        | Native Kotlin + JNI app; floating caption overlay for streams and face-to-face mode for calls    |

All four clients share the same `VERSION` and byte-compatible session format, with zero external tracking SDKs.

---

## Install & Run

### 1. Prerequisites
- **Apple silicon Mac**: Works out of the box with on-device recognition.
- **Intel Mac, Windows, Linux, Android**: Add any supported AI service key (**OpenRouter**, **ZenMux**, **OpenAI-compatible**, or **Ling**) during first launch.

### 2. Build & Run from Source

<details open>
<summary><b>macOS</b> (macOS 14.4+, Xcode / Swift 6)</summary>

```bash
scripts/build.sh && open build/FlowWisper.app
scripts/test.sh
```

</details>

<details>
<summary><b>Linux</b> (Ubuntu 22.04 / 24.04, Python 3, GTK 3, libpulse)</summary>

```bash
# System dependencies
sudo apt install python3-gi gir1.2-gtk-3.0 libpulse0

# Run directly from source
./linux/bin/flowwisper

# Build portable tarball or run tests
linux/scripts/build.sh
linux/scripts/test.sh
```

</details>

<details>
<summary><b>Windows</b> (Windows 10 2004+, .NET 10 SDK)</summary>

```bash
windows/scripts/build.sh
# Outputs build/FlowWisper-win-x64/FlowWisper.exe (or RELEASE=1 for release binary)

windows/scripts/test.sh
```

</details>

<details>
<summary><b>Android</b> (Android 10+, Android SDK & adb)</summary>

```bash
android/scripts/build.sh
android/scripts/install.sh

android/scripts/test.sh
```

</details>

<details>
<summary><b>Website & Encrypted Share Service</b></summary>

```bash
python3 scripts/site.py
node --test server/test/unit.test.mjs
```

</details>
