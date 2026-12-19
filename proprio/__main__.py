import argparse
import subprocess
import tempfile
from pathlib import Path
from urllib.error import URLError

from .core import chat, record, speak, transcribe


def main():
    parser = argparse.ArgumentParser(description="PROPRIO local voice assistant")
    parser.add_argument("--model", default="qwen3:4b")
    parser.add_argument("--whisper-model", type=Path,
                        default=Path("~/Models/whisper/ggml-base.bin").expanduser())
    parser.add_argument("--language", default="pt")
    parser.add_argument("--text", action="store_true", help="Use typed input")
    args = parser.parse_args()
    args.whisper_model = args.whisper_model.expanduser()
    if not args.text and not args.whisper_model.is_file():
        parser.error(f"Whisper model not found: {args.whisper_model}")
    messages = [{"role": "system", "content": "You are PROPRIO. Respond concisely in Portuguese."}]
    print("PROPRIO — type sair or say it in text mode to quit.")
    while True:
        try:
            if args.text:
                prompt = input("You: ").strip()
                if prompt.lower() == "sair":
                    break
            else:
                if input("Enter to record, or q to quit: ").strip().lower() == "q":
                    break
                with tempfile.TemporaryDirectory(prefix="proprio-") as directory:
                    audio = Path(directory) / "utterance.wav"
                    record(audio)
                    prompt = transcribe(audio, args.whisper_model, args.language)
                print(f"Transcription: {prompt}")
                if not prompt or input("Send? [Y/n] ").strip().lower() == "n":
                    continue
            if not prompt:
                continue
            pending = messages + [{"role": "user", "content": prompt}]
            reply = chat(pending, args.model)
            messages = pending + [{"role": "assistant", "content": reply}]
            print(f"PROPRIO: {reply}")
            speak(reply)
        except (EOFError, KeyboardInterrupt):
            print("\nStopped.")
            break
        except FileNotFoundError as exc:
            print(f"Missing executable or file: {exc}. Check the setup guide.")
            break
        except (OSError, RuntimeError, subprocess.SubprocessError, URLError, KeyError, ValueError) as exc:
            print(f"Unable to complete turn: {exc}")


if __name__ == "__main__":
    main()
