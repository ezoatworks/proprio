# PROPRIO

A local-first AI assistant for macOS, built incrementally with Ollama, Qwen3 4B, whisper.cpp, and native macOS speech.

**Name:** PROPRIO, inspired by David Bohm's phrase “proprioception of thought.” This is a conceptual naming inspiration, not a claim that the software implements Bohm's philosophy.

**Repository:** [ezoatworks/proprio](https://github.com/ezoatworks/proprio) (private)

## Contents

- [Project overview](#project-overview)
- [Current status](#current-status)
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

## Documentation

Read the full [project guide](docs/PROJECT.md) for the setup record, conversational architecture diagrams, repository contents, privacy limits, references, and milestones. Its diagrams follow [zoat-visual-mermaid](https://github.com/enogrob/project-skills/tree/main/skills/zoat-visual-mermaid) with `visual_profile: :conversational`.

## Next milestone

Verify the push-to-talk voice loop on the Mac and review Portuguese transcription quality.

## Run the voice prototype

See [Voice loop setup and verification](docs/VOICE_LOOP.md).
