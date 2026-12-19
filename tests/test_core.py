import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from proprio.core import chat, speak, transcribe


class CoreTests(unittest.TestCase):
    @patch("proprio.core.urllib.request.urlopen")
    def test_chat(self, urlopen):
        response = MagicMock()
        response.__enter__.return_value.read.return_value = '{"message":{"content":" Olá "}}'.encode("utf-8")
        urlopen.return_value = response
        self.assertEqual(chat([{"role": "user", "content": "Oi"}], "test"), "Olá")
        request = urlopen.call_args.args[0]
        self.assertFalse(json.loads(request.data)["stream"])
        self.assertEqual(request.full_url, "http://127.0.0.1:11434/api/chat")

    @patch("proprio.core.subprocess.run")
    def test_transcribe(self, run):
        with tempfile.TemporaryDirectory() as directory:
            audio = Path(directory) / "utterance.wav"
            audio.with_suffix(".txt").write_text(" Olá ", encoding="utf-8")
            self.assertEqual(transcribe(audio, Path("model.bin"), "pt"), "Olá")
            self.assertIn("-otxt", run.call_args.args[0])

    @patch.dict("os.environ", {"PROPRIO_VOICE": ""})
    @patch("proprio.core.subprocess.run")
    def test_speech_uses_stdin(self, run):
        speak("Olá")
        self.assertEqual(run.call_args.args[0], ["say", "-v", "Luciana", "-f", "-"])
        self.assertEqual(run.call_args.kwargs["input"], "Olá")

    @patch.dict("os.environ", {"PROPRIO_VOICE": "Eddy (Portuguese (Brazil))"})
    @patch("proprio.core.subprocess.run")
    def test_speech_voice_override(self, run):
        speak("Olá")
        self.assertEqual(run.call_args.args[0], ["say", "-v", "Eddy (Portuguese (Brazil))", "-f", "-"])


if __name__ == "__main__":
    unittest.main()
