"""Local recording, transcription, dialogue and speech adapters."""
import json
import os
import signal
import subprocess
import urllib.request
from pathlib import Path


def record(path: Path) -> None:
    """Record until Enter is pressed, with a 60-second maximum."""
    process = subprocess.Popen([
        "rec", "-q", "-r", "16000", "-c", "1", "-b", "16",
        "-e", "signed-integer", str(path), "trim", "0", "60",
    ], stdin=subprocess.DEVNULL)
    try:
        input("Speaking now. Press Enter to stop.")
    finally:
        if process.poll() is None:
            process.send_signal(signal.SIGINT)
        process.wait(timeout=10)
    if not path.exists() or path.stat().st_size <= 44:
        raise RuntimeError("No audio recorded. Check microphone permission.")


def transcribe(path: Path, model: Path, language: str) -> str:
    prefix = path.with_suffix("")
    subprocess.run([
        "whisper-cli", "-m", str(model), "-f", str(path), "-l", language,
        "-nt", "-otxt", "-of", str(prefix),
    ], check=True, stdout=subprocess.DEVNULL)
    return prefix.with_suffix(".txt").read_text(encoding="utf-8").strip()


def chat(messages: list[dict], model: str) -> str:
    body = json.dumps({"model": model, "messages": messages, "stream": False}).encode()
    request = urllib.request.Request(
        "http://127.0.0.1:11434/api/chat", data=body,
        headers={"Content-Type": "application/json"}, method="POST",
    )
    with urllib.request.urlopen(request, timeout=180) as response:
        return json.load(response)["message"]["content"].strip()


def speak(text: str) -> None:
    voice = os.environ.get("PROPRIO_VOICE") or "Luciana"
    subprocess.run(["say", "-v", voice, "-f", "-"], input=text, text=True, check=True)
