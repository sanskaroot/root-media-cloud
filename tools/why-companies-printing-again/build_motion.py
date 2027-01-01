#!/usr/bin/env python3
import argparse,json,re,difflib
from pathlib import Path
from html import escape
GROUPS=[
("सोचिए",[("01_digital_future.png","भविष्य डिजिटल है","THE DIGITAL PROMISE")]),
("जिस दुनिया ने हमें",[("02_digital_promise.png","जिस दुनिया ने हमें डिजिटल बनाया","A NEW DEPENDENCY")]),
("सबसे जरूरी डेटा",[("05_critical_printout.png","सबसे जरूरी डेटा","CRITICAL RECORDS")]),
("प्रिंटआउट क्यों",[("03_data_everywhere.png","हर जगह हमारा डेटा","DATA EVERYWHERE"),("04_paper_returns.png","कागज़ की वापसी","PAPER RETURNS"),("02_printer_revival.png","प्रिंटिंग फिर चर्चा में","PRINTING REVIVAL")]),
("साइबर हमलों",[("06_cyber_attack.png","साइबर हमलों का खतरा","CYBER RISK"),("03_cyber_threat.png","डिजिटल खतरे का दूसरा पहलू","THREAT LANDSCAPE")]),
("बैंकिंग सिस्टम बंद",[("07_system_failure.png","जब सिस्टम बंद हो जाए","SYSTEM FAILURE"),("08_bank_access_blocked.png","बैंक तक पहुँच रुक जाए","ACCESS DENIED")]),
("क्लाउड अकाउंट",[("09_cloud_account_locked.png","क्लाउड अकाउंट लॉक हो जाए","CLOUD LOCKOUT")]),
("डिजिटल दस्तावेज़",[("10_documents_out_of_reach.png","दस्तावेज़ हाथ से निकल जाएँ","DATA OUT OF REACH")]),
("Xerox के शेयर",[("11_xerox_printer.png","Xerox और प्रिंटिंग की वापसी","PRINTING BUSINESS"),("12_stock_market_surge.png","शेयर में जबरदस्त उछाल","MARKET MOMENTUM")]),
("कंपनी के शेयर",[("13_market_volatility.png","कहानी सिर्फ शेयर की नहीं","BEYOND THE STOCK")]),
("भरोसा",[("14_digital_trust.png","डिजिटल सिस्टम पर भरोसा","TRUST IN TECHNOLOGY"),("15_trust_fragility.png","भरोसे की नाज़ुक कड़ी","FRAGILE TRUST")]),
("बांग्लादेश",[("16_bangladesh_banking.png","बांग्लादेश: बैंकिंग सेवाएँ","BANGLADESH"),("04_banking_disruption.png","ऑनलाइन बैंकिंग में रुकावट","BANKING DISRUPTION")]),
("पुर्तगाल",[("17_portugal_banking.png","पुर्तगाल: डिजिटल बैंकिंग","PORTUGAL")]),
("फ्रांस",[("18_france_finance.png","फ्रांस: वित्तीय साइबर जोखिम","FRANCE")]),
("भारत में भी",[("19_india_banking.png","भारत: बैंकिंग साइबर फ्रॉड","INDIA")]),
("अब एक मिनट",[("20_global_cyber_risk.png","वैश्विक साइबर जोखिम","GLOBAL RISK"),("05_global_finance_network.png","दुनिया का वित्तीय नेटवर्क","GLOBAL FINANCE")]),
("रुककर",[("21_pause_reflect.png","अब अपने बारे में सोचिए","PAUSE & REFLECT")]),
("बैंक स्टेटमेंट",[("22_bank_statement.png","आपका बैंक स्टेटमेंट","BANK STATEMENT"),("06_critical_documents.png","महत्वपूर्ण दस्तावेज़","CRITICAL DOCUMENTS")]),
("प्रॉपर्टी",[("23_property_documents.png","प्रॉपर्टी के कागज़","PROPERTY RECORDS")]),
("इंश्योरेंस",[("24_insurance_documents.png","इंश्योरेंस के दस्तावेज़","INSURANCE RECORDS")]),
("पहचान",[("25_identity_records.png","पहचान के रिकॉर्ड","IDENTITY RECORDS")]),
("वित्तीय रिकॉर्ड",[("26_financial_records.png","वित्तीय रिकॉर्ड","FINANCIAL RECORDS")]),
("सुरक्षित कॉपी",[("27_safe_copy_question.png","क्या सुरक्षित कॉपी है?","ARE YOU PREPARED?")]),
("डिजिटल सुविधा",[("28_digital_convenience.png","डिजिटल सुविधा ज़रूरी है","DIGITAL CONVENIENCE")]),
("निर्भरता",[("29_hidden_dependency.png","निर्भरता का छिपा जोखिम","HIDDEN DEPENDENCY")]),
("जोखिम",[("30_risk_invisible.png","खतरा हमेशा दिखाई नहीं देता","INVISIBLE RISK")]),
("प्रिंट कॉपी",[("31_paper_archive.png","सुरक्षित प्रिंट कॉपी","PHYSICAL BACKUP")]),
("साथ ही उनका",[("32_document_protection.png","महत्वपूर्ण दस्तावेज़ सुरक्षित रखें","PROTECT YOUR RECORDS")]),
("डिजिटल बैकअप",[("33_digital_backup.png","सुरक्षित डिजिटल बैकअप","DIGITAL BACKUP"),("07_secure_backup.png","बैकअप की दूसरी परत","BACKUP LAYER")]),
("क्योंकि असली समझदारी",[("34_two_layer_resilience.png","कागज़ और डिजिटल—दोनों","TWO-LAYER RESILIENCE"),("08_digital_and_paper.png","दोनों माध्यमों का संतुलन","PAPER + DIGITAL")]),
("मुश्किल वक्त",[("35_access_when_needed.png","मुश्किल वक्त में भी पहुँच","ACCESS WHEN IT MATTERS")]),
("डिजिटल रहिए",[("36_final_message.png","डिजिटल रहिए, सतर्क रहिए","STAY DIGITAL. STAY READY.")])]
def norm(s): return re.sub(r"[^0-9a-z\u0900-\u097f]+","",s.casefold())
def load_timing_words(path):
 try:
  data=json.loads(Path(path).read_text(encoding="utf-8"))
 except (OSError,json.JSONDecodeError) as exc:
  raise ValueError(f"invalid or unreadable timing JSON: {path}: {exc}") from exc
 if not isinstance(data,dict): raise ValueError("timing JSON root must be an object")
 words=data.get("segments")
 if not isinstance(words,list) or len(words)<35: raise ValueError("word alignment too small; no equal-duration fallback")
 for i,word in enumerate(words):
  if not isinstance(word,dict) or not isinstance(word.get("text"),str) or not word["text"].strip():
   raise ValueError(f"invalid timing token at index {i}")
  if not isinstance(word.get("start"),(int,float)) or not isinstance(word.get("end"),(int,float)) or word["end"]<=word["start"]:
   raise ValueError(f"invalid timing window at token index {i}")
 return words
def validate_scene_assets(scene_specs,asset_dir):
 missing=sorted({x["filename"] for x in scene_specs if not (Path(asset_dir)/x["filename"]).is_file()})
 if missing: raise FileNotFoundError("missing scene assets: "+", ".join(missing))
 return True
def schedule_starts(targets,duration,min_scene_seconds=.9):
 if not targets: raise ValueError("no scene targets")
 if duration<=0: raise ValueError("audio duration must be positive")
 count=len(targets); minimum=min(min_scene_seconds,duration/(count+1))
 starts=[]
 for i,target in enumerate(targets):
  target=float(target)
  if not 0<=target<=duration: raise ValueError(f"scene target outside audio: {target}")
  lower=0.0 if i==0 else starts[-1]+minimum
  upper=duration-minimum*(count-1-i)
  if upper<lower: raise ValueError("cannot fit minimum scene windows into narration")
  starts.append(min(max(target,lower),upper))
 return starts
def find_anchor(anchor,words,after):
 target="".join(norm(x) for x in anchor.split()); toks=[norm(w["text"]) for w in words]
 best=None
 for i in range(after,len(toks)):
  for n in range(max(1,len(anchor.split())-1),len(anchor.split())+2):
   got="".join(toks[i:i+n])
   if not got: continue
   score=difflib.SequenceMatcher(None,target,got).ratio()
   if best is None or score>best[0]: best=(score,i)
 if not best or best[0]<.68: raise ValueError(f"voice anchor not found/confidence low: {anchor}: {best}")
 return best[1],best[0]
def main():
 p=argparse.ArgumentParser()
 for k in ("words","assets","out","storyboard"): p.add_argument("--"+k,required=True)
 p.add_argument("--audio-duration",type=float,required=True); a=p.parse_args()
 words=load_timing_words(a.words)
 marks=[];cursor=0
 for anchor,items in GROUPS:
  idx,score=find_anchor(anchor,words,cursor); marks.append((words[idx]["start"],anchor,items,score));cursor=idx+1
 scene_specs=[]
 for k,(start,anchor,items,score) in enumerate(marks):
  end=marks[k+1][0] if k+1<len(marks) else a.audio_duration
  if end<=start: raise SystemExit("non-monotonic voice anchors")
  for j,(fn,title,kicker) in enumerate(items):
   target=start+(end-start)*j/len(items)
   asset=Path(a.assets)/fn
   if not asset.is_file(): raise SystemExit("missing scene asset: "+fn)
   scene_specs.append({"filename":fn,"title":title,"kicker":kicker,"target":target,"anchor":anchor,"confidence":score})
 validate_scene_assets(scene_specs,a.assets)
 starts=schedule_starts([x["target"] for x in scene_specs],a.audio_duration)
 scenes=[]
 for i,spec in enumerate(scene_specs):
  s=starts[i];e=starts[i+1] if i+1<len(starts) else a.audio_duration
  if e-s<.35: raise SystemExit("scheduled scene window below hard safety floor: "+spec["filename"])
  scenes.append({"id":i+1,"filename":spec["filename"],"title":spec["title"],"kicker":spec["kicker"],"start":round(s,3),"end":round(e,3),"anchor":spec["anchor"],"confidence":round(spec["confidence"],3)})
 if scenes[0]["start"]!=0 or abs(scenes[-1]["end"]-a.audio_duration)>.001: raise SystemExit("scene schedule does not cover full narration")
 if any(scenes[i]["end"]>scenes[i+1]["start"]+.001 for i in range(len(scenes)-1)): raise SystemExit("scene schedule overlaps or is non-monotonic")
 caps=[];chunk=[]
 for w in words:
  if chunk and (len(chunk)>=6 or w["start"]-chunk[-1]["end"]>.48): caps.append(chunk);chunk=[]
  chunk.append(w)
 if chunk:caps.append(chunk)
 captions=[{"start":c[0]["start"],"end":c[-1]["end"],"text":" ".join(w["text"] for w in c)} for c in caps]
 sb={"schema_version":"1.0.0","timing_source":"approved Hindi script; phrase-weighted estimated timing against measured Maya2 narration duration; no ASR","audio_duration":a.audio_duration,"word_count":len(words),"scene_count":len(scenes),"scene_minimum_seconds":round(min(.9,a.audio_duration/(len(scenes)+1)),3),"scene_schedule":"ordered semantic anchors with bounded minimum-duration windows","scenes":scenes,"captions":captions}
 Path(a.storyboard).parent.mkdir(parents=True,exist_ok=True);Path(a.storyboard).write_text(json.dumps(sb,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 sec=[]
 for s in scenes:
  i=s["id"];sec.append(f'<section class="shot" id="shot{i}"><img class="plate" src="assets/{escape(s["filename"])}"><div class="shade"></div><div class="hud"><span>SANSKAROOT / FIELD NOTES</span><span>{i:02d} / {len(scenes):02d}</span></div><div class="copy"><small>{escape(s["kicker"])}</small><h1>{escape(s["title"])}</h1></div><div class="progress"><i></i></div></section>')
 caphtml="".join(f'<div class="spoken" id="cap{i}">{escape(c["text"])}</div>' for i,c in enumerate(captions))
 anim=[]
 for s in scenes:
  i=s["id"];start=s["start"];end=s["end"];dur=end-start
  anim.append(f'const e{i}=document.querySelector("#shot{i}");tl.set(e{i},{{autoAlpha:1}},{start});tl.fromTo(e{i}.querySelector(".plate"),{{scale:1.17,xPercent:{-3 if i%2 else 3},yPercent:2}},{{scale:1.035,xPercent:{3 if i%2 else -3},yPercent:-2,duration:{dur},ease:"none",immediateRender:false}},{start});tl.fromTo(e{i}.querySelector(".copy"),{{y:38,autoAlpha:0}},{{y:0,autoAlpha:1,duration:.55,ease:"power3.out",immediateRender:false}},{start+.12});tl.to(e{i}.querySelector(".progress i"),{{scaleX:1,duration:{dur},ease:"none"}},{start});tl.to(e{i},{{autoAlpha:0,duration:.26}},{max(start,end-.26)});')
 for i,c in enumerate(captions): anim.append(f'tl.set("#cap{i}",{{autoAlpha:1,y:0}},{c["start"]});tl.to("#cap{i}",{{autoAlpha:0,y:-8,duration:.12}},{c["end"]});')
 html=f"""<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>Printing Again — Sanskaroot</title><style>
@font-face{{font-family:'Noto Sans Devanagari';src:url('./assets/NotoSansDevanagari-Regular.ttf') format('truetype');font-weight:400 800;font-style:normal;}}
*{{box-sizing:border-box}}html,body{{margin:0;width:1280px;height:720px;overflow:hidden;background:#05080d;color:#f8f4eb;font-family:'Noto Sans Devanagari','Noto Sans Devanagari',sans-serif}}
#root{{position:relative;width:1280px;height:720px;overflow:hidden}}.shot{{position:absolute;inset:0;overflow:hidden;opacity:0;visibility:hidden}}
.plate{{position:absolute;width:100%;height:100%;object-fit:cover;transform:scale(1.12);filter:saturate(.86) contrast(1.1)}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,#030810e8,#03081020 85%),linear-gradient(0deg,#000b,transparent 65%)}}
.hud{{position:absolute;top:36px;left:62px;right:62px;display:flex;justify-content:space-between;font:700 13px 'Noto Sans Devanagari';letter-spacing:3px;color:#e7c994}}
.copy{{position:absolute;left:74px;bottom:130px;max-width:940px;text-shadow:0 5px 25px #000}}.copy small{{display:block;color:#e9bd73;font:800 15px 'Noto Sans Devanagari';letter-spacing:3.5px;margin-bottom:18px}}.copy h1{{font-size:56px;line-height:1.22;margin:0;font-weight:800}}
.progress{{position:absolute;bottom:0;left:0;right:0;height:5px;background:#fff3}}.progress i{{display:block;height:100%;background:linear-gradient(90deg,#d99a4c,#f5dfb1);transform:scaleX(0);transform-origin:left}}
#three-layer{{position:absolute;inset:0;z-index:90;pointer-events:none}}#captions{{position:absolute;z-index:120;left:70px;right:70px;bottom:38px;height:55px;display:flex;align-items:center;justify-content:center;pointer-events:none}}
.spoken{{position:absolute;left:0;right:0;text-align:center;opacity:0;visibility:hidden;font-size:23px;font-weight:700;color:#fff8e8;text-shadow:0 2px 8px #000;background:linear-gradient(90deg,transparent,#07101be8 12%,#07101be8 88%,transparent);padding:8px 20px}}
.brand{{position:absolute;right:62px;top:38px;z-index:130;font:700 11px 'Noto Sans Devanagari';letter-spacing:2px;color:#e6c38d}}
</style></head><body><main id="root" class="clip" data-composition-id="root" data-width="1280" data-height="720" data-duration="{a.audio_duration}">{''.join(sec)}<div id="three-layer"></div><div id="captions">{caphtml}</div><div class="brand">SANSKAROOT • DIGITAL RESILIENCE</div></main>
<script src="./node_modules/gsap/dist/gsap.min.js"></script><script type="module">
import * as THREE from './node_modules/three/build/three.module.js';
const host=document.querySelector('#three-layer');const scene=new THREE.Scene();const camera=new THREE.PerspectiveCamera(42,1280/720,.1,80);camera.position.set(0,0,12);
const renderer=new THREE.WebGLRenderer({{alpha:true,antialias:true,powerPreference:'low-power'}});renderer.setPixelRatio(1);renderer.setSize(1280,720);renderer.setClearColor(0x000000,0);host.appendChild(renderer.domElement);
scene.add(new THREE.AmbientLight(0xffffff,1.1));const light=new THREE.PointLight(0xe7bd79,25,40);light.position.set(-4,4,7);scene.add(light);
const rig=new THREE.Group();scene.add(rig);const particles=[];
for(let i=0;i<72;i++){{const o=new THREE.Mesh(new THREE.SphereGeometry(.018+(i%3)*.01,6,6),new THREE.MeshBasicMaterial({{color:i%4?0x78b6c4:0xe8c58c,transparent:true,opacity:.35}}));o.position.set(Math.sin(i*12.9898)*8.5,Math.sin(i*7.233)*5,Math.sin(i*3.117)*2);rig.add(o);particles.push(o);}}
const grid=new THREE.GridHelper(20,34,0x6d9ca4,0x31505b);grid.position.y=-4.5;grid.material.transparent=true;grid.material.opacity=.16;rig.add(grid);
const rings=[];for(let i=0;i<3;i++){{const o=new THREE.Mesh(new THREE.TorusGeometry(1+i*.55,.009,6,90),new THREE.MeshBasicMaterial({{color:0xe8c58c,transparent:true,opacity:.32}}));o.position.set(4.2,1.1,-1-i*.4);o.rotation.x=.7+i*.2;rig.add(o);rings.push(o);}}
const pages=[];for(let i=0;i<5;i++){{const o=new THREE.Mesh(new THREE.BoxGeometry(.72,.95,.035),new THREE.MeshStandardMaterial({{color:0xe7e1d3,transparent:true,opacity:.15,roughness:.8}}));o.position.set(-4.3+i*.4,-.5+i*.12,-1.5-i*.1);o.rotation.z=(i-2)*.12;rig.add(o);pages.push(o);}}
const tl=gsap.timeline({{paused:true}});{''.join(anim)}
tl.to(camera.position,{{x:1,y:.2,z:10.8,duration:{a.audio_duration},ease:"none"}},0);tl.to(rig.rotation,{{y:.16,z:-.05,duration:{a.audio_duration},ease:"none"}},0);tl.to(rings.map(x=>x.rotation),{{z:Math.PI*2,duration:{a.audio_duration},ease:"none"}},0);tl.eventCallback('onUpdate',()=>renderer.render(scene,camera));window.__timelines=window.__timelines||{{}};window.__timelines.root=tl;renderer.render(scene,camera);
</script></body></html>"""
 Path(a.out).parent.mkdir(parents=True,exist_ok=True);Path(a.out).write_text(html,encoding="utf-8")
 print(json.dumps({"scenes":len(scenes),"captions":len(captions),"words":len(words),"matched_anchors":len(marks)}))
if __name__=="__main__":main()
