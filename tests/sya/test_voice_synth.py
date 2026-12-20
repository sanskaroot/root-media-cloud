import unittest
from pathlib import Path
import importlib.util

MODULE_PATH = Path(__file__).resolve().parents[2] / "tools" / "sya" / "voice_synth.py"
spec = importlib.util.spec_from_file_location("voice_synth", MODULE_PATH)
voice_synth = importlib.util.module_from_spec(spec)
spec.loader.exec_module(voice_synth)


class VoiceSynthContractTests(unittest.TestCase):
    def test_empty_text_rejected(self):
        with self.assertRaises(ValueError):
            voice_synth.validate_text("  \n ")

    def test_text_limit_enforced(self):
        with self.assertRaises(ValueError):
            voice_synth.validate_text("x" * 8001)

    def test_hindi_text_preserved(self):
        value = "नमस्कार, आज हम एक नए विषय को समझेंगे।"
        self.assertEqual(voice_synth.validate_text(value), value)

    def test_unknown_engine_rejected(self):
        with self.assertRaises(ValueError):
            voice_synth.synthesize("नमस्कार", Path("out.wav"), engine="unknown")

    def test_edge_voice_must_be_hi_in_neural(self):
        import os
        old = os.environ.get("SYA_EDGE_TTS_VOICE")
        os.environ["SYA_EDGE_TTS_VOICE"] = "en-US-GuyNeural"
        try:
            with self.assertRaises(RuntimeError):
                voice_synth.synthesize_edge_tts("नमस्कार", Path("unused.wav"))
        finally:
            if old is None:
                os.environ.pop("SYA_EDGE_TTS_VOICE", None)
            else:
                os.environ["SYA_EDGE_TTS_VOICE"] = old


if __name__ == "__main__":
    unittest.main()
