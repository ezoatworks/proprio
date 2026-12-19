# PROPRIO

A local-first AI assistant for macOS, built incrementally with Ollama, Qwen3 4B, whisper.cpp, and native macOS speech.

**Name:** PROPRIO, inspired by David Bohm's phrase “proprioception of thought.” This is a conceptual naming inspiration, not a claim that the software implements Bohm's philosophy.

**Repository:** [ezoatworks/proprio](https://github.com/ezoatworks/proprio) (private)

## Contents

- [Project overview](#project-overview)
- [Current status](#current-status)
- [Quick start](#quick-start)
- [Documentation](#documentation)
- [Progress checklist](#progress-checklist)

## Project overview

PROPRIO is a local-first voice assistant prototype for macOS. Its current working path accepts typed prompts, sends them to a local Ollama model, and speaks the reply with macOS `say`. A push-to-talk implementation now connects Whisper transcription to the assistant. Real microphone integration still needs verification on macOS.

## Current status

- Ollama and Qwen3 4B are installed and responding locally.
- The Python terminal prototype has produced and spoken a reply.
- whisper.cpp and its base model are installed; microphone transcription produced text.
- The first sample mixed English and Portuguese despite the `-l pt` setting, so transcription quality needs review.
- Persistent memory, calendar actions, and computer-control tools are planned, not implemented.

## Progress checklist

### Done

- [x] Implement push-to-talk Whisper handoff in `proprio/` (Mac verification pending).

- [x] Local Ollama chat with Qwen3 4B.
- [x] Typed Python prototype sends prompts to Ollama and speaks replies with macOS `say`.
- [x] whisper.cpp installed and base model downloaded.
- [x] Microphone capture produced a transcription.
- [x] Repository transferred to `ezoatworks/proprio`.

### In progress

- [ ] Review Portuguese transcription quality; the first sample mixed English and Portuguese.

### Remaining

- [ ] Compare the original local prototype with the new modular implementation on the Mac.
- [ ] Add inspectable local memory and a first read-only tool.
- [ ] Add calendar actions with explicit permission and confirmation.
- [ ] Consider a graphical interface and broader computer control after the voice loop is reliable.

See the detailed [project checklist and notes](docs/PROJECT.md#progress-checklist).

## Quick start

Run these commands in Terminal from the repository root on macOS. You need
Python 3.10 or later, Homebrew, Ollama, SoX, and whisper.cpp.

### 1. Update and check the environment

```bash
git switch main
git pull --ff-only origin main
python3 --version
ollama list
command -v rec
command -v whisper-cli
```

Install missing dependencies as needed:

```bash
brew install sox whisper.cpp
ollama pull qwen3:4b
```

Start the Ollama app if its local server is not running. For voice input, the
multilingual Whisper model should be at
`~/Models/whisper/ggml-base.bin`. Download it if missing:

```bash
mkdir -p ~/Models/whisper
curl -L --fail https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin \
  -o ~/Models/whisper/ggml-base.bin
```

### 2. Run the automated tests

```bash
python3 -m unittest discover -s tests -v
```

The three unit tests use mocks. They check the adapters without using the
microphone or a live model.

### 3. Try the voice loop

```bash
python3 -m proprio
```

1. Press Enter to start recording and allow Terminal microphone access if prompted.
2. Say “Olá, PROPRIO. Como você está hoje?”
3. Press Enter to stop, then review the transcription.
4. Press Enter to send it, or type `n` to discard it.
5. Listen for the spoken reply. Type `q` at the next recording prompt to quit.

For a test without the microphone or Whisper:

```bash
python3 -m proprio --text
```

The voice test succeeds when the transcription matches your speech and macOS
speaks the model's reply. See the [full voice loop guide](docs/VOICE_LOOP.md)
for troubleshooting and options.

## Documentation

Read the full [project guide](docs/PROJECT.md) for the setup record, conversational architecture diagrams, repository contents, privacy limits, references, and milestones. Its diagrams follow [zoat-visual-mermaid](https://github.com/enogrob/project-skills/tree/main/skills/zoat-visual-mermaid) with `visual_profile: :conversational`.

## Next milestone

Verify the push-to-talk voice loop on the Mac and review Portuguese transcription quality.
