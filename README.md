# Proprio

A local-first AI assistant for macOS, built incrementally with Ollama, Qwen3 4B, whisper.cpp, and native macOS speech.

**Name:** Proprio, inspired by David Bohm's phrase “proprioception of thought.” This is a conceptual naming inspiration, not a claim that the software implements Bohm's philosophy.

**Repository move:** The project is currently hosted at [enogrob/project-alexa-in-mac](https://github.com/enogrob/project-alexa-in-mac). Its intended destination is [ezoatworks/proprio](https://github.com/ezoatworks/proprio); repository transfer is still pending.

## Contents

- [Project overview](#project-overview)
- [Current status](#current-status)
- [Documentation](#documentation)
- [Progress checklist](#progress-checklist)

## Project overview

Proprio is a local-first voice assistant prototype for macOS. Its current working path accepts typed prompts, sends them to a local Ollama model, and speaks the reply with macOS `say`. Microphone capture has been observed with whisper.cpp; connecting its transcription to the assistant remains the next integration task.

## Current status

- Ollama and Qwen3 4B are installed and responding locally.
- The Python terminal prototype has produced and spoken a reply.
- whisper.cpp and its base model are installed; microphone transcription produced text.
- The first sample mixed English and Portuguese despite the `-l pt` setting, so transcription quality needs review.
- Persistent memory, calendar actions, and computer-control tools are planned, not implemented.

## Progress checklist

### Done

- [x] Local Ollama chat with Qwen3 4B.
- [x] Typed Python prototype sends prompts to Ollama and speaks replies with macOS `say`.
- [x] whisper.cpp installed and base model downloaded.
- [x] Microphone capture produced a transcription.

### In progress

- [ ] Review Portuguese transcription quality; the first sample mixed English and Portuguese.

### Remaining

- [ ] Connect Whisper to the assistant.
- [ ] Commit the local prototype source and refactor the app into modules.
- [ ] Add inspectable local memory and a first read-only tool.
- [ ] Add calendar actions with explicit permission and confirmation.
- [ ] Consider a graphical interface and broader computer control after the voice loop is reliable.
- [ ] Transfer the repository to `ezoatworks/proprio`.

See the detailed [project checklist and notes](docs/PROJECT.md#progress-checklist).

## Documentation

Read the full [project guide](docs/PROJECT.md) for the setup record, conversational architecture diagrams, repository contents, privacy limits, references, and milestones. Its diagrams follow [zoat-visual-mermaid](https://github.com/enogrob/project-skills/tree/main/skills/zoat-visual-mermaid) with `visual_profile: :conversational`.

## Next milestone

Review Portuguese transcription quality, connect Whisper to the assistant, and then complete the repository transfer.
