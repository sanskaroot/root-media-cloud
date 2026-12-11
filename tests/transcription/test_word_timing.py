import importlib.util, json, tempfile, unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("word_timing",Path(__file__).parents[1]/"transcription"/"word_timing.py")
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

class WordTimingTests(unittest.TestCase):
    def setUp(self):
        self.payload={"transcription":[{"tokens":[
            {"text":" नमस्ते","timestamps":{"from":"0ms","to":"420ms"}},
            {"text":" भारत","timestamps":{"from":"430ms","to":"900ms"}},
            {"text":"!","timestamps":{"from":"900ms","to":"980ms"}}
        ]}]}
    def test_devanagari_and_matras_preserved(self):
        result=m.normalize_tokens(self.payload)
        self.assertEqual([x["text"] for x in result["segments"]],["नमस्ते","भारत","!"])
    def test_srt_timestamps_and_unicode(self):
        out=m.write_srt(m.normalize_tokens(self.payload))
        self.assertIn("00:00:00,000 --> 00:00:00,420",out)
        self.assertIn("नमस्ते",out)
    def test_vtt_header_and_timestamps(self):
        out=m.write_vtt(m.normalize_tokens(self.payload))
        self.assertTrue(out.startswith("WEBVTT\n\n"))
        self.assertIn("00:00:00.430 --> 00:00:00.900",out)
    def test_numeric_seconds(self):
        p={"segments":[{"tokens":[{"text":"हिंदी","start":1.2,"end":1.8}]}]}
        self.assertEqual(m.normalize_tokens(p)["segments"][0]["start"],1.2)
    def test_rejects_invalid_interval(self):
        p={"segments":[{"tokens":[{"text":"गलत","start":"500ms","end":"400ms"}]}]}
        with self.assertRaises(ValueError): m.normalize_tokens(p)
    def test_empty_transcription_is_valid_empty_result(self):
        self.assertEqual(m.normalize_tokens({"transcription":[]})["segments"],[])
    def test_missing_timestamps_are_not_fabricated(self):
        p={"transcription":[{"tokens":[{"text":"अनुमान","text2":"x"}]}]}
        self.assertEqual(m.normalize_tokens(p)["segments"],[])
    def test_long_hour_timestamp(self):
        self.assertEqual(m.stamp(3661.25),"01:01:01.250")

if __name__=="__main__": unittest.main()
