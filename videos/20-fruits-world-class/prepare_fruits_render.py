#!/usr/bin/env python3
"""Prepare the 20 Fruits v7.4 HTML composition from the verified voice-cache manifest."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
data = json.loads((ROOT / "reel_data.json").read_text(encoding="utf-8"))
assert len(data.get("segments", [])) == 22, "voice manifest must contain 22 timed segments"
assert len(data.get("fruits", [])) == 20, "scene manifest must contain 20 fruits"
duration = float(data["total_duration"])
assert 30.0 < duration < 600.0, f"implausible timeline duration: {duration}"

html = f"""<!doctype html>
<html lang="hi"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>20 Fruits — Explainer Engine v7.4</title>
<style>
@font-face{{font-family:'Noto Sans Devanagari';src:url('assets/fonts/noto-sans-devanagari-devanagari-400-normal.woff2') format('woff2');font-style:normal;font-weight:100 900;font-display:swap}}
*{{box-sizing:border-box}}html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;font-family:'Noto Sans Devanagari',Arial,sans-serif;background:#fff}}
#stage{{position:relative;width:1920px;height:1080px;overflow:hidden;background:linear-gradient(135deg,#fffef9,#f4f9ff)}}
#top{{position:absolute;left:95px;right:95px;top:48px;display:flex;justify-content:space-between;font-size:25px;font-weight:800;color:#334155}}
#board{{position:absolute;left:95px;top:145px;width:820px;height:770px;border:5px solid #e2e8f0;border-radius:35px;background:#fff;box-shadow:0 25px 70px #1e293b16;padding:55px}}
#art{{position:absolute;right:120px;top:175px;width:700px;height:580px;display:flex;align-items:center;justify-content:center}}
#name{{font-size:76px;font-weight:900;color:#172033;margin-top:25px}}#spell{{font-family:Arial,sans-serif;font-size:43px;font-weight:800;letter-spacing:5px;color:#171717;margin-top:30px}}#hindi{{font-size:54px;font-weight:800;color:#2463d6;margin-top:28px}}
#caption{{position:absolute;left:100px;right:100px;bottom:55px;text-align:center;font-size:37px;font-weight:800;color:#16233a}}
#demo{{position:absolute;right:150px;bottom:170px;padding:18px 30px;border-radius:30px;background:#fff5d6;color:#8a4b00;font-size:26px;font-weight:800}}
#count{{font-family:Arial,sans-serif;color:#64748b}}
</style></head><body>
<div id="stage" class="clip" data-composition-id="meta-muse-v7-4" data-width="1920" data-height="1080" data-duration="{duration:.3f}">
<div id="top"><span>SANSKAROOT • LITTLE LEARNERS</span><span id="count">20 FRUITS • ENGLISH + हिंदी</span></div>
<section id="board"><div style="font-size:25px;color:#64748b;font-weight:800">LET’S LEARN A NEW FRUIT</div><div id="name"></div><div id="spell"></div><div id="hindi"></div></section>
<div id="art"></div><div id="demo">LOOK • SAY • REMEMBER</div><div id="caption"></div>
</div><script src="assets/vendor/gsap.min.js"></script><script src="fruit_engine.js"></script>
</body></html>"""
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"FRUIT_COMPOSITION_READY duration={duration:.3f}s scenes=22 fruits=20")
