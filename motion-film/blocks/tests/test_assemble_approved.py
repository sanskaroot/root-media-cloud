import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ASSEMBLER = Path(__file__).resolve().parents[1] / "assemble_approved.py"

def run(cmd):
    subprocess.run(cmd,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

class ApprovedAssemblyIntegrationTests(unittest.TestCase):
    def test_27_approved_fixture_clips_assemble_with_real_ffmpeg(self):
        with tempfile.TemporaryDirectory() as td:
            root=Path(td); blocks=root/"blocks"; blocks.mkdir()
            rows=[]
            for i in range(1,28):
                clip=blocks/f"block-{i:02d}.mp4"
                color=f"0x{(i*7919)%0xFFFFFF:06x}"
                run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-i",
                     f"color=c={color}:s=1920x1080:r=30","-t","0.4","-an","-c:v","libx264",
                     "-preset","ultrafast","-crf","28","-pix_fmt","yuv420p","-r","30",
                     "-fps_mode","cfr",str(clip)])
                rows.append({"block":i,"status":"APPROVED","run_id":1000+i,
                    "artifact_name":f"fixture-{i}","sha256":digest(clip),
                    "render_duration_seconds":0.4,"rendered_commit":"fixture",
                    "reviewed_by":"test-fixture","approved_at":"fixture","notes":"synthetic test only"})
            audio=root/"narration.wav"
            run(["ffmpeg","-hide_banner","-loglevel","error","-y","-f","lavfi","-i",
                 "sine=frequency=440:sample_rate=48000","-t","8.2","-c:a","pcm_s16le",str(audio)])
            manifest=root/"manifest.json"
            manifest.write_text(json.dumps({"schema_version":1,"source_duration_seconds":8.2,
                "transition_handle_seconds":0.1,"blocks":rows}),encoding="utf-8")
            output=root/"master.mp4"; qc=root/"qc.json"
            run([sys.executable,str(ASSEMBLER),"--manifest",str(manifest),"--blocks-dir",str(blocks),
                 "--audio",str(audio),"--output",str(output),"--qc-output",str(qc)])
            report=json.loads(qc.read_text())
            self.assertEqual(report["result"],"PASS",report)
            self.assertEqual(len(report["transition_offsets_seconds"]),26)
            self.assertTrue(output.is_file() and output.stat().st_size>10000)

if __name__=="__main__":
    unittest.main()
