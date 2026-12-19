# PROPRIO voice loop

This first implementation uses push-to-talk. Press Enter to begin, press Enter
to stop, review the transcription, and send it to the local model. The reply
is printed and spoken by macOS. Recording is capped at 60 seconds. Temporary
audio and transcription files are removed after each turn.

## Requirements

- macOS with Python 3.10 or later
- Ollama running locally with `qwen3:4b` installed
- whisper.cpp with `whisper-cli` available on PATH
- A multilingual Whisper model at `~/Models/whisper/ggml-base.bin`
- SoX with the `rec` command and microphone permission for Terminal

Install missing command-line dependencies with Homebrew.

```bash
brew install sox whisper.cpp
ollama pull qwen3:4b
command -v rec
command -v whisper-cli
```

Download the multilingual model if it is not already present.

```bash
mkdir -p ~/Models/whisper
curl -L --fail https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.bin \
  -o ~/Models/whisper/ggml-base.bin
```

Start the Ollama application or run `ollama serve` if the local server is
not already running.

## Run

From the repository root:

```bash
python3 -m proprio
```

Use `q` at the recording prompt to quit. At the transcription prompt, enter
`n` to discard the utterance. Text mode needs no microphone or Whisper model.

```bash
python3 -m proprio --text
python3 -m proprio --language en
python3 -m proprio --whisper-model ~/Models/whisper/ggml-base.bin --model qwen3:4b
```

## Speech voice

PROPRIO uses the macOS Brazilian Portuguese voice Luciana by default.
List installed Brazilian Portuguese voices with:

```bash
say -v '?' | grep pt_BR
```

To select another installed voice for a session, set `PROPRIO_VOICE`:

```bash
PROPRIO_VOICE="Eddy (Portuguese (Brazil))" python3 -m proprio
```

The name must match the voice listing on your Mac.

## Verify

```bash
python3 -m unittest discover -s tests -v
```

Try several short Portuguese phrases and compare the transcription with what
you said. Check that the assistant replies once and speech finishes before
recording starts again. If capture fails, check macOS microphone permissions
for Terminal and the availability of SoX's audio input driver.

Unit tests mock external commands and HTTP. Real microphone, speech and
Ollama integration must be verified on the Mac. Conversation history lasts
until the process exits. Persistent memory and computer control are pending.

## References

- [whisper.cpp CLI](https://github.com/ggml-org/whisper.cpp/tree/master/examples/cli)
- [Ollama API](https://github.com/ollama/ollama/blob/main/docs/api.md)
- [SoX](https://sox.sourceforge.net/)
