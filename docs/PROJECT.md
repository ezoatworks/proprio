# PROPRIO — Project Guide

> The setup record below describes the November 12 baseline. This branch adds a push-to-talk implementation. See [Voice loop setup and verification](VOICE_LOOP.md) for the new code and pending macOS checks.

**Status updated:** November 12, 2026  
**Target machine:** Mac mini M4, 16 GB unified memory  
**Repository:** [ezoatworks/proprio](https://github.com/ezoatworks/proprio) (private)

> This guide separates completed and observed work from planned behavior. Items marked planned are not implemented or verified yet.

## Contents

- [Project overview](#project-overview)
- [Current status](#current-status)
- [Architecture](#architecture)
- [Installation and setup](#installation-and-setup)
- [Repository contents](#repository-contents)
- [Privacy and current limits](#privacy-and-current-limits)
- [Progress checklist](#progress-checklist)
- [References](#references)

## Project overview

PROPRIO is a local-first voice assistant project for macOS in small, verifiable steps. The initial prototype combines a local language model, typed chat, and spoken replies. The next milestone is connecting microphone transcription to that conversation loop.

The name PROPRIO is inspired by David Bohm's phrase “proprioception of thought”; this is a conceptual naming inspiration, not a claim that the software implements Bohm's philosophy. The project uses [zoat-visual-mermaid](https://github.com/enogrob/project-skills/tree/main/skills/zoat-visual-mermaid) with `visual_profile: :conversational`. Mermaid diagrams use concise, conversational labels, functional emoji, natural capsule geometry for flowcharts, and labeled phase boundaries where they clarify the process. These are editable architecture maps, not a formal ZOAT runtime specification.

## Current status

| Component | Status | Evidence / notes |
|---|---|---|
| Ollama | Installed and working | Local model responses were received |
| Qwen3 4B | Installed | `ollama list` showed 2.5 GB |
| Qwen2.5 0.5B | Installed | Initial small-model test; response quality was limited |
| Python terminal prototype | Created and run | `~/assistente_local.py` accepted typed prompts and called Ollama |
| macOS speech output | Working | `say` test succeeded; assistant reply was spoken |
| Homebrew | Installed | `brew --version` returned Homebrew 7.0.11 |
| whisper.cpp | Installed | `whisper-stream --help` ran and identified Apple M4 Metal backend |
| Whisper base model | Downloaded | `~/Models/whisper/ggml-base.bin`, approximately 141 MB |
| Microphone capture | Observed working | `whisper-stream` displayed transcribed text |
| Portuguese transcription quality | Under review | Initial output: `[Música] Hello, hello. Tudo bem com vocês?` while configured with `-l pt` |
| Whisper-to-assistant handoff | Not implemented | Transcription has not yet been connected to the Python app |
| Persistent memory, calendar, tools | Planned | Not implemented |

The Python prototype is currently on the Mac at `~/assistente_local.py`; its source has not yet been committed to this repository.

## Architecture

### Conversational interaction map

This map shows the working typed path and the intended spoken path. Microphone capture has been observed; the Whisper-to-assistant handoff remains pending.

```mermaid
sequenceDiagram
    actor You as 👤 You
    participant Whisper as 🎙️ Whisper
    participant Assistant as 🧩 Assistant
    participant Ollama as 🧠 Ollama / Qwen3
    participant Say as 🔊 macOS say

    alt Current path — typed prompt
        You->>Assistant: Type a request
    else Planned path — spoken prompt
        You->>Whisper: Speak a request
        Whisper-->>Assistant: Send the transcription
    end

    Assistant->>Ollama: POST to localhost:11434/api/chat
    Ollama-->>Assistant: Return reply text
    Assistant->>Say: Read the reply aloud
    Say-->>You: Play spoken response
```

**Reading key:** The current typed path reaches the local Ollama API and the reply is spoken by macOS. The spoken path is the next integration target; the diagram does not claim that this handoff already works.

### ZOAT / IOP design correspondence

This is a conceptual design aid, not an implemented ZOAT or HOLOFLUX runtime. It applies the project principle that the assistant should understand a request and check sufficiency before realizing a response or action.

```mermaid
flowchart TD
    R(["🗣️ Request"])

    subgraph Inquiry["🧭 Understand"]
        U(["🔎 Intent and context"])
        S(["❓ Enough information?"])
        C(["💬 Clarify request"])
        U --> S
        S -->|No| C
        C --> U
    end

    subgraph Response["⚙️ Respond"]
        A(["🧠 Prepare response"])
        E(["🔊 Speak response"])
        A --> E
    end

    R --> U
    S -->|Yes| A

    style R fill:#D6EAF8,stroke:#496F91,color:#3E342C
    style U fill:#FFE4A8,stroke:#936600,color:#3E342C
    style S fill:#F2D4E8,stroke:#92517D,color:#3E342C
    style C fill:#D6EAF8,stroke:#496F91,color:#3E342C
    style A fill:#DDEDC0,stroke:#607C2E,color:#3E342C
    style E fill:#CDEEE4,stroke:#317C6B,color:#3E342C
    style Inquiry fill:#FFF8DC,stroke:#D6BD72,color:#3E342C
    style Response fill:#F5F5F2,stroke:#B8BAB4,color:#3E342C
```

**Reading key:** The arrows express a proposed order. The model's answer does not prove that understanding is correct. Tool execution, calendar changes, and computer control are not implemented; future tools should use explicit code-side permissions and confirmation.

## Installation and setup

### 1. Install Ollama and download a model

Ollama was already present on the project Mac. Its official macOS installer is available at [ollama.com/download/mac](https://ollama.com/download/mac).

The installed models were confirmed with:

```bash
ollama list
```

Run the conversational model with:

```bash
ollama run qwen3:4b
```

The smaller `qwen2.5:0.5b` model was used as an initial installation check. It worked but gave a weak answer; Qwen3 4B responded more clearly.

### 2. Test local macOS speech

```bash
say "Hello, Roberto. I am running on your Mac."
```

### 3. Run the text-and-speech prototype

The Python prototype reads a prompt from the Terminal, calls the Ollama chat endpoint at `http://localhost:11434/api/chat`, prints the answer, and passes it to macOS `say`.

```bash
python3 ~/assistente_local.py
```

Type a prompt at `Você:` and type `sair` to quit. The script keeps conversation history in process memory only; it is lost when the program exits.

### 4. Install whisper.cpp and fetch the model

Homebrew is installed on the Mac. The recorded setup commands are:

```bash
brew install whisper.cpp
mkdir -p ~/Models/whisper
curl -L "https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin" \
  -o ~/Models/whisper/ggml-base.bin
```

The help command was verified:

```bash
whisper-stream --help
```

### 5. Test microphone transcription

```bash
whisper-stream \
  -m ~/Models/whisper/ggml-base.bin \
  -l pt \
  -t 4
```

The Mac displayed `[Start speaking]` and transcribed speech. The first observed output mixed English and Portuguese, so test more short Portuguese phrases and review model behavior before connecting it to the assistant. Stop the stream with **Control+C**. Allow Terminal microphone access if macOS requests it.

The conversational sequence map contains two paths: the typed path is working; the spoken path is a target flow. The handoff from Whisper to the Python assistant is still pending. That status is stated here rather than in a Mermaid note so the sequence diagram remains compatible with the target renderer.

## Repository contents

| Path | Purpose |
|---|---|
| `README.md` | Short project overview, current status, and documentation entry point |
| `docs/PROJECT.md` | This setup record, architecture maps, status, privacy notes, milestones, and references |
| `images/project.png` | Existing project illustration |\n| `images/proprio.png` | Blue-circle emoji identity for PROPRIO |
| `resources/` | Project resources; currently includes a placeholder and a project link |
| `.github/` | GitHub project metadata / placeholder |
| `.gitignore` | Ignores local `src/`, icon files, and macOS `.DS_Store` |

Model weights, personal audio, and local configuration should stay out of Git unless the repository intentionally establishes a safe, documented way to distribute them.

## Privacy and current limits

- Ollama serves the model locally, and the prototype calls `localhost`; macOS `say` performs speech output on the Mac.
- whisper.cpp runs transcription locally. Model installation and package setup require internet access, but that is separate from local inference.
- The microphone test showed transcription output, but language accuracy needs further review.
- The current conversation history is temporary process memory, not durable assistant memory.
- No calendar, camera, face recognition, mobile app, or general computer-control feature has been implemented.
- Future tools must have narrow permissions, validate inputs in code, and ask for confirmation before consequential changes. Do not rely on model text alone to authorize an action.

## Progress checklist

### Completed

- [x] Install and verify Ollama on the Mac.
- [x] Download Qwen3 4B and confirm it responds locally.
- [x] Test macOS `say` for local spoken output.
- [x] Create and run the Python terminal prototype for typed prompt → Ollama → spoken reply.
- [x] Install whisper.cpp and download `ggml-base.bin`.
- [x] Confirm microphone capture and observe a Whisper transcription.

### In progress

- [ ] Review Portuguese transcription quality with several short samples. The first sample mixed English and Portuguese even with `-l pt`.

### Remaining

- [ ] Connect Whisper transcription to the Python assistant, handling complete utterances without repeatedly submitting partial fragments.
- [ ] Commit the currently local `~/assistente_local.py` source to this repository so setup is reproducible.
- [ ] Refactor input/transcription, dialogue, speech, and tools into separate modules.
- [ ] Add optional local persistent memory with inspect, edit, and delete controls.
- [ ] Add a low-risk read-only tool.
- [ ] Add calendar access with explicit permission and confirmation before creating or changing events.
- [ ] Consider a graphical interface and broader computer control after the voice loop is reliable.

## References

- [Ollama for macOS — official download](https://ollama.com/download/mac)
- [Qwen3 model library entry](https://ollama.com/library/qwen3:4b)
- [Ollama chat API documentation](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [whisper.cpp repository and documentation](https://github.com/ggml-org/whisper.cpp)
- [Homebrew formula for whisper.cpp](https://formulae.brew.sh/formula/whisper.cpp)
- [whisper.cpp GGML models](https://huggingface.co/ggerganov/whisper.cpp/tree/main)
- [ZOAT Visual Mermaid skill](https://github.com/enogrob/project-skills/tree/main/skills/zoat-visual-mermaid)

---

**Next action:** review Portuguese transcription quality, then implement the Whisper → assistant → Ollama → macOS speech loop.
