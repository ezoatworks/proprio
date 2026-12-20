![PROPRIO — Your voice. Your AI. Your machine.](images/cover.webp)

# PROPRIO

A local-first AI assistant for macOS, built incrementally with Ollama, Qwen3 4B, whisper.cpp, and native macOS speech.

**Name:** PROPRIO, inspired by David Bohm's phrase “proprioception of thought.” This is a conceptual naming inspiration, not a claim that the software implements Bohm's philosophy.

**Repository:** [ezoatworks/proprio](https://github.com/ezoatworks/proprio) (private)

## Contents

- [Project overview](#project-overview)
  - [Architecture](#architecture)
- [Current status](#current-status)
- [Quick start](#quick-start)
- [Documentation](#documentation)
- [Progress checklist](#progress-checklist)

## Project overview

PROPRIO is a local-first voice assistant prototype for macOS. It supports push-to-talk voice input and typed prompts, local inference through Ollama, and spoken replies through native macOS speech. The Python CLI coordinates the adapters and maintains conversation history in memory for the current session.

### Architecture

The diagram follows [zoat-visual-mermaid](https://github.com/enogrob/project-skills/tree/main/skills/zoat-visual-mermaid), using `visual_profile: :conversational`.

The current implementation is a local, sequential voice pipeline with a human confirmation step before inference.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "13px"}, "flowchart": {"wrappingWidth": 200, "minNodeWidth": 0, "padding": 8}}}%%
flowchart TD
    U(["👤 User"]):::io
    subgraph MAC["💻 Local macOS runtime"]
        CLI(["⚙️ Python CLI"]):::control
        R(["🎙️ SoX recorder"]):::io
        W(["📝 whisper.cpp"]):::io
        C(["❓ Send transcript?"]):::gate
        H(["💬 Session history"]):::control
        O(["🔗 Ollama API"]):::model
        Q(["🧠 Qwen3 4B"]):::model
        S(["🔊 macOS say · Luciana"]):::io
        CLI -->|Voice mode| R
        R -->|Temporary WAV| W
        W -->|Transcript| C
        C -->|No| CLI
        C -->|Yes| H
        CLI -->|Text mode| H
        H -->|Local HTTP| O
        O --> Q
        Q -->|Generated reply| O
        O -->|Response text| P(["📄 Print reply"]):::control
        P --> S
    end
    U --> CLI
    S -->|Spoken reply| U

    classDef io fill:#CDEEE4,stroke:#317C6B,color:#3E342C;
    classDef control fill:#D6EAF8,stroke:#496F91,color:#3E342C;
    classDef gate fill:#FFE4A8,stroke:#936600,color:#3E342C;
    classDef model fill:#E3D1F2,stroke:#8050A1,color:#3E342C;
```

| Component | Responsibility |
| --- | --- |
| `proprio/__main__.py` | CLI, push-to-talk loop, confirmation, session history and error handling |
| `proprio/core.py` | Recording, transcription, chat and speech adapters |
| SoX | Captures mono 16 kHz audio, up to 60 seconds |
| whisper.cpp | Converts audio to text locally; Portuguese is the default language |
| Ollama / Qwen3 4B | Generates replies via the local `/api/chat` endpoint |
| macOS say | Speaks replies using Luciana by default |
| `tests/test_core.py` | Four mocked unit tests for chat, transcription and voice selection |

Audio and transcription files are held in a temporary directory and removed after transcription. Conversation history is held in memory during the session, not persisted by PROPRIO. The model request uses localhost and waits for the complete response before speech begins. Persistent memory and external tools are future work, not part of this architecture.

## Current status

- Ollama and Qwen3 4B are installed and responding locally.
- The Python terminal prototype has produced and spoken a reply.
- whisper.cpp and its base model are installed; microphone transcription produced text.
- A live voice-loop trial produced a correct transcript and a Portuguese reply. Luciana was selected after listening to installed Brazilian Portuguese voices; broader transcription and latency testing remains open.
- Persistent memory, calendar actions, and computer-control tools are planned, not implemented.

## Progress checklist

### Done

- [x] Implement push-to-talk Whisper handoff in `proprio/` (initial live trial completed).

- [x] Local Ollama chat with Qwen3 4B.
- [x] Typed Python prototype sends prompts to Ollama and speaks replies with macOS `say`.
- [x] whisper.cpp installed and base model downloaded.
- [x] Microphone capture produced a transcription.
- [x] Repository transferred to `ezoatworks/proprio`.

### In progress

- [ ] Review Portuguese transcription quality; the first sample mixed English and Portuguese.

### Remaining

- [ ] Expand live testing across Portuguese utterances and measure response latency.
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

The four unit tests use mocks. They check the adapters without using the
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

To select another installed macOS voice, set `PROPRIO_VOICE`, for example:

```bash
PROPRIO_VOICE="Luciana" python3 -m proprio
```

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

Evaluate Portuguese transcription accuracy and end-to-end latency across more live voice turns.
