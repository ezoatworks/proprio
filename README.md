# Local Alexa for Mac

A local-first voice assistant project for macOS, built incrementally with Ollama, Qwen3 4B, whisper.cpp, and native macOS speech.

## Contents

- [Project overview](#project-overview)
- [Current status](#current-status)
- [Documentation](#documentation)
- [Next milestone](#next-milestone)

## Project overview

The current prototype accepts typed prompts, sends them to a local Ollama model, and speaks the reply with macOS `say`. Microphone capture has been observed with whisper.cpp. Connecting transcription to the assistant is the next integration task.

## Current status

- Ollama and Qwen3 4B are installed and responding locally.
- The Python terminal prototype has produced and spoken a reply.
- whisper.cpp and its base model are installed; microphone transcription produced text.
- The first sample mixed English and Portuguese despite the `-l pt` setting, so transcription quality needs review.
- Persistent memory, calendar actions, and computer-control tools are planned, not implemented.

## Documentation

Read the full [project guide](docs/PROJECT.md) for the setup record, conversational architecture diagrams, repository contents, privacy limits, references, and next milestones. Its diagrams follow [`zoat-visual-mermaid`](https://github.com/enogrob/project-skills/tree/main/skills/zoat-visual-mermaid) with `visual_profile: :conversational`.

## Next milestone

Evaluate Portuguese transcription quality, then connect Whisper to the existing Ollama-and-speech loop.
