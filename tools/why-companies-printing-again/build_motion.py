#!/usr/bin/env python3
import argparse, subprocess
from pathlib import Path
from html import escape

SCENES = [
("01_digital_future.png","भविष्य डिजिटल है"),("02_digital_promise.png","डिजिटल दुनिया का वादा"),
("03_data_everywhere.png","हर जगह हमारा डेटा"),("04_paper_returns.png","कागज़ फिर लौट रहा है"),
("05_critical_printout.png","सबसे जरूरी रिकॉर्ड"),("06_cyber_attack.png","साइबर हमले का खतरा"),
("07_system_failure.png","सिस्टम अचानक बंद"),("08_bank_access_blocked.png","बैंक तक पहुँच रुक जाए"),
("09_cloud_account_locked.png","क्लाउड अकाउंट लॉक"),("10_documents_out_of_reach.png","दस्तावेज़ हाथ से दूर"),
("11_xerox_printer.png","प्रिंटिंग की वापसी"),("12_stock_market_surge.png","Xerox के शेयर में उछाल"),
("13_market_volatility.png","बाजार में हलचल"),("14_digital_trust.png","डिजिटल सिस्टम पर भरोसा"),
("15_trust_fragility.png","भरोसा कितना मजबूत?"),("16_bangladesh_banking.png","बांग्लादेश: बैंकिंग सेवाएँ"),
("17_portugal_banking.png","पुर्तगाल: डिजिटल बैंकिंग"),("18_france_finance.png","फ्रांस: वित्तीय साइबर जोखिम"),
("19_india_banking.png","भारत: बैंकिंग साइबर फ्रॉड"),("20_global_cyber_risk.png","जोखिम पूरी दुनिया में"),
("21_pause_reflect.png","अब अपने बारे में सोचिए"),("22_bank_statement.png","बैंक स्टेटमेंट"),
("23_property_documents.png","प्रॉपर्टी के कागज़"),("24_insurance_documents.png","इंश्योरेंस दस्तावेज़"),
("25_identity_records.png","पहचान के रिकॉर्ड"),("26_financial_records.png","वित्तीय रिकॉर्ड"),
("27_safe_copy_question.png","सुरक्षित कॉपी है?"),("28_digital_convenience.png","डिजिटल सुविधा जरूरी है"),
("29_hidden_dependency.png","निर्भरता का छिपा जोखिम"),("30_risk_invisible.png","खतरा हमेशा दिखता नहीं"),
("31_paper_archive.png","सुरक्षित प्रिंट कॉपी"),("32_document_protection.png","दस्तावेज़ों की सुरक्षा"),
("33_digital_backup.png","सुरक्षित डिजिटल बैकअप"),("34_two_layer_resilience.png","दोहरी सुरक्षा"),
("35_access_when_needed.png","मुश्किल वक्त में पहुँच"),("36_final_message.png","डिजिटल रहिए, सतर्क रहिए")]

def main():
 p=argparse.ArgumentParser();p.add_argument("--audio",required=True);p.add_argument("--assets",required=True);p.add_argument("--out",required=True);a=p.parse_args()
 audio=Path(a.audio);assets=Path(a.assets);out=Path(a.out)
 dur=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(audio)],text=True).strip())
 missing=[n for n,_ in SCENES if not (assets/n).is_file()]
 if missing: raise SystemExit("Missing assets: "+",".join(missing))
 step=dur/len(SCENES); sections=[]; anim=[]
 for i,(name,cap) in enumerate(SCENES):
  start=i*step; end=(i+1)*step
  sections.append(f'<section class="scene" id="s{i}" style="z-index:{i+1}"><img class="hero" src="assets/{escape(name)}"><div class="shade"></div><div class="top"><b>SANSKAROOT • EXPLAINER</b><b>{i+1:02d} / 36</b></div><div class="caption"><small>DIGITAL RESILIENCE</small><h1>{escape(cap)}</h1></div><div class="bar"><i></i></div></section>')
  anim.append(f'const s{i}=document.querySelector("#s{i}");tl.set(s{i},{{autoAlpha:1}},{start:.4f});tl.fromTo(s{i}.querySelector(".hero"),{{scale:1.15,xPercent:{-2 if i%2==0 else 2}}},{{scale:1.02,xPercent:{2 if i%2==0 else -2},duration:{step:.4f},ease:"none"}},{start:.4f});tl.fromTo(s{i}.querySelector(".caption"),{{y:35,autoAlpha:0}},{{y:0,autoAlpha:1,duration:.6,ease:"power3.out"}},{start+.12:.4f});tl.to(s{i}.querySelector(".bar i"),{{scaleX:1,duration:{step:.4f},ease:"none"}},{start:.4f});tl.to(s{i},{{autoAlpha:0,duration:.4}},{max(start,end-.4):.4f});')
 html=f'''<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>Printing Again</title><style>
*{{box-sizing:border-box}}html,body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#05080d;color:#fff;font-family:"Noto Sans Devanagari",Arial,sans-serif}}
#stage{{position:relative;width:1280px;height:720px;overflow:hidden}}.scene{{position:absolute;inset:0;opacity:0;visibility:hidden;overflow:hidden;background:#070b11}}
.hero{{position:absolute;width:100%;height:100%;object-fit:cover;filter:saturate(.88) contrast(1.08);transform:scale(1.1)}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,#030810dd,#03081030 85%),linear-gradient(0deg,#0009,transparent 60%)}}
.top{{position:absolute;top:38px;left:65px;right:65px;display:flex;justify-content:space-between;font:700 15px Arial;letter-spacing:3px;color:#ead8b5}}
.caption{{position:absolute;left:75px;right:160px;bottom:125px;text-shadow:0 4px 22px #000}}small{{color:#e7b967;font:700 15px Arial;letter-spacing:4px}}h1{{font-size:58px;line-height:1.2;margin:18px 0 0;font-weight:800}}
.bar{{position:absolute;bottom:0;left:0;right:0;height:6px;background:#ffffff33}}.bar i{{display:block;height:100%;background:#e7b967;transform:scaleX(0);transform-origin:left}}
</style></head><body><main id="stage" class="clip" data-composition-id="printing-again-v1" data-width="1280" data-height="720" data-duration="{dur:.4f}">{''.join(sections)}</main><script src="./node_modules/gsap/dist/gsap.min.js"></script><script>const tl=gsap.timeline({{paused:true}});{''.join(anim)}window.__timelines=window.__timelines||{{}};window.__timelines.root=tl;</script></body></html>'''
 out.parent.mkdir(parents=True,exist_ok=True);out.write_text(html,encoding="utf-8")
 print(f"COMPOSITION_READY scenes=36 duration={dur:.3f}s")
if __name__=="__main__":main()
