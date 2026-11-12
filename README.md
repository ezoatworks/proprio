# Local Alexa for Mac

A local-first voice assistant project for macOS, starting with Ollama, Qwen3 4B, the native macOS `say` command, and whisper.cpp.

## Project status

- Local text chat with Qwen3 4B is working through Ollama.
- The Python terminal prototype calls Ollama locally and speaks replies with `say`.
- whisper.cpp is installed and its base model is downloaded.
- Microphone capture/transcription has been observed. The initial Portuguese test mixed English and Portuguese, so transcription quality still needs review.
- Speech-to-assistant integration, persistent memory, calendar actions, and computer-control tools are future work.

## Documentation

See [docs/PROJECT.md](docs/PROJECT.md) for the installation record, architecture diagrams, component responsibilities, privacy boundaries, references, and next steps.

## Repository

[enogrob/project-alexa-in-mac](https://github.com/enogrob/project-alexa-in-mac)
