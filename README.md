<p align="center">
  <img src="Resources/icon.png" width="112" height="112" alt="Flow Wisper icon">
</p>

<h1 align="center">Flow Wisper</h1>

<p align="center">
  <strong>Understand your teammates. Speak your language.</strong><br>
  Live translated captions, two-way spoken replies through a virtual microphone, and timestamped meeting notes across Mac, Windows, Linux, Android, and iOS — built for <strong>Hindi · Tamil · Indian English</strong> and global engineering teams.
</p>

<p align="center">
  <a href="https://flow-wisper-ishantsingh24s-projects.vercel.app"><strong>Live Judge Portal (Vercel)</strong></a> ·
  <a href="#one-command-docker-quick-start"><strong>Run with Docker (Port 3000)</strong></a> ·
  <a href="#high-level-architecture"><strong>Architecture</strong></a> ·
  <a href="#install--build-from-source"><strong>Native Builds</strong></a>
</p>

---

## Actual Product in Action (Live Translation, Transcription & Notes)

Screenshots captured directly from the running **Flow Wisper** Linux desktop client (`python3 -m flowwisper.app`) showing real-time bilingual English ↔ Hindi transcription, structured AI meeting notes, action items, and session replay:

<p align="center">
  <img src="Resources/screenshots/app-records.png" width="100%" alt="Flow Wisper Desktop App — Live Bilingual Transcript, Structured Notes, Conclusions & To-dos">
</p>

<p align="center">
  <img src="Resources/screenshots/app-transcript.png" width="380" alt="Flow Wisper Floating Live Bilingual Transcript Overlay">
</p>

---

## Live Preview & Interactive Judge Portal

Try the interactive **Judge Access & Live Setup Portal** online at **[flow-wisper-ishantsingh24s-projects.vercel.app](https://flow-wisper-ishantsingh24s-projects.vercel.app)** or locally on `http://localhost:3000` with one Docker command (no API keys required).

<p align="center">
  <img src="Resources/screenshots/dashboard-hero.png" width="100%" alt="Flow Wisper Judge Portal Hero and Live Release Call Simulator">
</p>

<details>
<summary><b>More screenshots: Interactive Horizontal Walkthrough &amp; Multi-Device Setup Terminal</b></summary>

<p align="center">
  <img src="Resources/screenshots/dashboard-walkthrough.png" width="100%" alt="Flow Wisper Horizontal Problem and Live Flow Walkthrough">
</p>

<p align="center">
  <img src="Resources/screenshots/dashboard-setup.png" width="100%" alt="Flow Wisper Multi-Device Setup Script Generator">
</p>

</details>

---

## One-Command Docker Quick Start

Starts immediately with **no secret keys** (no OpenAI, Google, or cloud credentials needed):

```bash
docker compose up --build
```

Open **[http://localhost:3000](http://localhost:3000)** to launch the interactive **Flow Wisper Judge Portal** — complete with the live call simulator, horizontal failure-mode walkthrough, architecture inspector, rollout metrics, and downloadable `git clone` setup scripts for macOS, Windows, Linux, Android, and iOS.

---

## Where Multilingual Calls Break Down

Cross-language calls still break in real time. Existing tools either clutter calls with third-party meeting bots, lag during fast handoffs, or only translate one way.

| Problem | What Happens on Real Calls | How Flow Wisper Fixes It |
| --- | --- | --- |
| **1. Missed instructions** | A Tokyo lead moves the release to Friday during a call with the India team; an engineer misses the date and two offices plan for different days. | Streams **live bilingual captions** directly on your desktop as teammates speak. |
| **2. A reply goes unheard** | An engineer spots a release blocker but loses seconds translating internally; by the time someone helps translate, the call has moved on. | Hold the **talk key**, speak naturally in Hindi/Tamil/English, and route your **translated voice** back through a virtual mic. |
| **3. Decisions fade** | Two teammates agree to test a fix before demo day, but raw notes never capture who owns it or when it was agreed. | Extracts structured **decisions + owners** linked via `seek()` back to exact audio timestamps. |
| **4. Meeting setup gets in the way** | A guest joins a client call where only the host can admit a meeting bot, yet needs translation the second the client speaks. | Captures **device playback audio locally** — zero meeting bots, works across Zoom, Meet, Teams, WhatsApp Desktop, and Discord. |

---

## One Release Call Across Two Countries (Tokyo ↔ Bengaluru)

> **Scenario:** Tokyo and Bengaluru decide whether to ship on Friday.

1. **Read as they speak** — **Yui** (Release Lead, Tokyo) asks in Japanese: *"Can we ship on Friday?"* **Aman** (QA Engineer, Bengaluru) reads the live translated caption in **Hindi** on a screen-share-hidden overlay.
2. **Speak back in your own language** — Aman holds the talk key and answers in Hindi: *"हाँ, मैं गुरुवार तक टेस्टिंग पूरी कर लूँगा।"* Yui immediately hears the translated spoken reply (*"Yes. I'll finish testing on Thursday."*) through Flow Wisper's virtual microphone.
3. **Check what was agreed** — Structured notes automatically link Aman's Thursday testing commitment to the exact audio timestamp (`seek()`).
4. **Bot-free calls** — Everyone else joins the exact same Zoom, Meet, or Teams call as usual.

---

## High-Level Architecture

<p align="center">
  <img src="Resources/hld.png" width="100%" alt="Flow Wisper High-Level Architecture">
</p>

> **Privacy Boundary:** *Cloud recognition receives audio. Translation and voice services receive text.*

- **Local Audio Core**: Captures system loopback playback (`ScreenCaptureKit` on Mac, `WASAPI` on Windows, `PulseAudio/PipeWire` on Linux, `MediaProjection` on Android), chunks turns with local VAD, and routes synthesized replies back into calls via virtual mic (`BlackHole 2ch`, `VB-Cable`, or native PulseAudio).
- **On-Device Speaker Voiceprints**: Runs 256-dim `WeSpeaker ResNet34-LM` speaker embeddings locally across platforms with zero external voice uploads.
- **Proposed India Pilot Stack**: **OpenAI** transcribes speech, **Gemini** translates using a project-specific **Word List**, and **Sarvam Bulbul** voices natural Indian-language replies while tracking cost per call hour across providers (`OpenRouter`, `ZenMux`, `OpenAI-compatible`, `Ling`).
- **Graceful Failover Built In**: If voice synthesis fails, translated captions continue uninterrupted; if cloud speech recognition drops, supported Apple silicon Macs fall back seamlessly to local on-device Apple Speech recognition.
- **Session Vault & E2E Share**: Stores audio (`.aac`), transcripts, `notes.md` / `.srt`, and `0600` key files locally on disk, with optional end-to-end encrypted web sharing.

---

## Workflow

<p align="center">
  <img src="Resources/workflow.png" width="100%" alt="Flow Wisper 4-Step Workflow">
</p>

1. **Capture Audio** — Start listening during any call or livestream; enable Room Mic for hybrid conference rooms.
2. **Live Captions** — Read bilingual subtitles, speaker labels, and live decisions in an overlay hidden from screen sharing.
3. **Speak Back** — Hold the push-to-talk key (right `⌥` on Mac, right `Ctrl` on Windows) so callers hear your translated voice directly.
4. **Export & Share** — Jump to exact audio moments from any decision, export Markdown/Word/SRT to local folders or Obsidian, or share an encrypted link.

---

## Who Benefits & Launch Plan

### Target Groups
- **Student teams** — Follow a mentor in Hindi or Tamil and ask technical questions in the language you know best.
- **Multinational teams** — Confirm release dates and explicit sign-off owners across global offices before the call ends.
- **Client delivery teams** — Replay exact client agreements (`seek()`) before updating scope.
- **Caption users** — Follow fast speakers by reading along and rechecking missed details without interrupting.

### Year-One Funnel (`10,000 → 2,000 → 500`)

| Funnel Stage | Count | Basis |
| --- | ---: | --- |
| **Planning Pool** | **10,000** | 20 company offices (×300 staff) + 8 colleges (×500 students) |
| **Eligible Cross-Language Callers** | **2,000** | ~20% taking cross-language calls on desktop systems |
| **Year-One Activated Target** | **500** | 1 in 4 eligible teammates adopting live translation on calls |

### 3-Phase Rollout
1. **Days 1–30 · First 50 Pilot Users** — Recruit 30 corporate staff via delivery leads at two multinational firms and 20 students through coding clubs; measure deadline recall accuracy and translated reply latency.
2. **Days 31–90 · 150 Active Users** — Ask office leads to invite overseas counterparts and expand campus cohorts via club referrals once weekly retention clears 40% in week four.
3. **Months 4–12 · 500 Activated Users** — Scale to 350 corporate staff and 150 students across departments and clubs, pricing team and campus plans from measured cost per translated hour.

---

## Supported Platforms

| Platform | Requirements | Highlights |
| --- | --- | --- |
| **Mac** | macOS 14.4+, Apple silicon / Intel | Native Swift app; Apple silicon runs on-device speech recognition offline without an API key |
| **Windows** | Windows 10 (2004+), x64 / ARM64 | Native C# / .NET 10 WPF app; system WASAPI loopback capture and virtual mic routing |
| **Linux** | Ubuntu 22.04 / 24.04 desktop | Native Python / GTK 3 app with built-in PulseAudio/PipeWire virtual microphone creation |
| **Android** | Android 10+ | Native Kotlin + JNI app; floating caption overlay for streams and face-to-face mode for calls |
| **iOS** | iOS 17+ / Simulator | Native Swift app with Live Activity caption support |

All clients share a unified `VERSION` and byte-compatible session format with zero third-party tracking SDKs.

---

## Install & Build from Source

<details open>
<summary><b>Docker (Judge Portal on Port 3000 — Zero Setup)</b></summary>

```bash
git clone https://github.com/IshantSingh24/Flow-Wisper.git
cd Flow-Wisper
docker compose up --build
# Open http://localhost:3000
```

</details>

<details>
<summary><b>macOS</b> (macOS 14.4+, Xcode / Swift 6)</summary>

```bash
scripts/build.sh && open build/FlowWisper.app
scripts/test.sh
```

</details>

<details>
<summary><b>Linux</b> (Ubuntu 22.04 / 24.04, Python 3, GTK 3, libpulse)</summary>

```bash
sudo apt-get update && sudo apt-get install -y python3-gi gir1.2-gtk-3.0 libpulse0
linux/native/build.sh
./linux/bin/flowwisper

# Build portable tarball or run tests
linux/scripts/build.sh
linux/scripts/test.sh
```

</details>

<details>
<summary><b>Windows</b> (Windows 10 2004+, .NET 10 SDK)</summary>

```powershell
dotnet publish windows/src/FlowWisper -c Release -r win-x64 -o windows/build/FlowWisper-win-x64
.\windows\build\FlowWisper-win-x64\FlowWisper.exe

# Run tests
dotnet build windows/tests/FlowWisper.Tests -o windows/build/tests
.\windows\build\tests\FlowWisper.Tests.exe
```

</details>

<details>
<summary><b>Android</b> (Android 10+, JDK 21, Android SDK &amp; NDK)</summary>

```bash
cd android
./scripts/gradle.sh :app:assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
./scripts/test.sh
```

</details>

<details>
<summary><b>Static Site Builder &amp; Encrypted Share Worker Tests</b></summary>

```bash
python3 scripts/site.py
node --test server/test/unit.test.mjs
```

</details>
