import importlib.util, unittest
from pathlib import Path
spec=importlib.util.spec_from_file_location("word_timing",Path(__file__).parents[2]/"transcription"/"word_timing.py")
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
        self.assertEqual([x["text"] for x in result["segments"]],["नमस्ते","भारत!"])
    def test_srt_timestamps_and_unicode(self):
        out=m.write_srt(m.normalize_tokens(self.payload))
        self.assertIn("00:00:00,000 --> 00:00:00,420",out)
        self.assertIn("नमस्ते",out)
    def test_vtt_header_and_timestamps(self):
        out=m.write_vtt(m.normalize_tokens(self.payload))
        self.assertTrue(out.startswith("WEBVTT\n\n"))
        self.assertIn("00:00:00.430 --> 00:00:00.980",out)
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
    def test_whisper_cpp_native_timestamp_and_subword_merge(self):
        p={"transcription":[{"tokens":[
            {"text":" सं","timestamps":{"from":"00:00:01.000","to":"00:00:01.200"}},
            {"text":"स्कार","timestamps":{"from":"00:00:01.200","to":"00:00:01.450"}},
            {"text":" रूट","timestamps":{"from":"00:00:01.460","to":"00:00:01.800"}},
            {"text":"!","timestamps":{"from":"00:00:01.800","to":"00:00:01.850"}}
        ]}]}
        words=m.normalize_tokens(p)["segments"]
        self.assertEqual([w["text"] for w in words],["संस्कार","रूट!"])
        self.assertEqual(words[0]["start"],1.0)
        self.assertEqual(words[0]["end"],1.45)
    def test_rejects_out_of_order_timestamps(self):
        p={"transcription":[{"tokens":[
            {"text":" पहला","timestamps":{"from":"00:00:02.000","to":"00:00:02.200"}},
            {"text":" दूसरा","timestamps":{"from":"00:00:01.000","to":"00:00:01.200"}}
        ]}]}
        with self.assertRaises(ValueError): m.normalize_tokens(p)
    def test_long_hour_timestamp(self):
        self.assertEqual(m.stamp(3661.25),"01:01:01.250")

    def test_whisper_cpp_comma_timestamp(self):
        p={"transcription":[{"tokens":[{"text":" हिंदी","timestamps":{"from":"00:00:00,250","to":"00:00:00,700"}}]}]}
        w=m.normalize_tokens(p)["segments"][0]
        self.assertEqual(w["start"],0.25)
        self.assertEqual(w["end"],0.7)
    def test_whisper_cpp_small_millisecond_offsets(self):
        p={"transcription":[{"tokens":[{"text":" समय","offsets":{"from":250,"to":700}}]}]}
        w=m.normalize_tokens(p)["segments"][0]
        self.assertEqual(w["start"],0.25)
        self.assertEqual(w["end"],0.7)

if __name__=="__main__": unittest.main()
