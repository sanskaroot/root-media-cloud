(function () {
"use strict";
const xhr=new XMLHttpRequest();xhr.open("GET","reel_data.json",false);xhr.send(null);
const data=JSON.parse(xhr.responseText),segments=data.segments,words=data.words,total=data.total_duration;
const root=document.getElementById("scene-root"),captions=document.getElementById("captions"),keyword=document.getElementById("keyword");
const count=document.getElementById("scene-count"),progress=document.getElementById("progress"),canvas=document.getElementById("bg"),ctx=canvas.getContext("2d");
let currentId="",lastPage=-1;
const palettes=[["#07111f","#132b40","#f5b544"],["#101528","#322348","#ffbd69"],["#071d2a","#0c4960","#5ed7d2"],["#1a1012","#45202b","#ff8066"],["#0c1728","#1e3b52","#8bd4ff"],["#1a160e","#48351d","#f8c15a"]];
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function drawBg(t,idx){
 const p=palettes[idx%palettes.length],g=ctx.createLinearGradient(0,0,720,1280);g.addColorStop(0,p[0]);g.addColorStop(1,p[1]);ctx.fillStyle=g;ctx.fillRect(0,0,720,1280);
 ctx.save();ctx.globalAlpha=.20;ctx.strokeStyle=p[2];ctx.lineWidth=1;const shift=(t*22)%80;
 for(let y=-80+shift;y<1360;y+=80){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(720,y-110);ctx.stroke();}
 for(let i=0;i<24;i++){const x=(i*137+Math.sin(t*.5+i)*30)%720;let y=(i*211-t*(18+i%4)*9)%1400;if(y<0)y+=1400;ctx.globalAlpha=.06+(i%4)*.018;ctx.fillStyle=p[2];ctx.beginPath();ctx.arc(x,y,18+(i%5)*9,0,Math.PI*2);ctx.fill();}
 ctx.restore();
}
function videoScene(src,label,headline,sub){
 return '<div class="scene"><video id="video-bg" muted playsinline preload="auto" src="'+esc(src)+'"></video><div class="video-shade"></div><div class="panel" style="z-index:3;text-align:center;max-width:590px"><div class="small-label">'+label+'</div><div class="hero" style="font-size:60px;margin-top:20px">'+headline+'</div><div class="sub">'+sub+'</div></div></div>';
}
function sceneHTML(s){
 if(s.asset) return videoScene(s.asset,"PRIMARY SOURCE FOOTAGE",s.highlights&&s.highlights[0]?s.highlights[0]:"वांग देशुन",s.text);
 switch(s.id){
 case "s01_too_late": return '<div class="scene"><div style="position:absolute;width:440px;height:440px;border:8px solid #ffffff28;border-radius:50%"><div style="position:absolute;left:50%;top:50%;width:8px;height:180px;background:#ffc857;transform-origin:top;transform:rotate(35deg)"></div><div style="position:absolute;left:50%;top:50%;width:8px;height:130px;background:#fff;transform-origin:top;transform:rotate(250deg)"></div></div><div class="hero" style="font-size:82px;z-index:2">बहुत <span style="color:#ffc857">देर?</span></div></div>';
 case "s02_meet_wang": return '<div class="scene"><div style="width:390px;height:560px;border-radius:190px 190px 70px 70px;background:radial-gradient(circle at 50% 24%,#d8c4a4 0 12%,#eee 13% 18%,#1c2735 19% 70%,#101722 71%);filter:drop-shadow(0 25px 40px #0008)"></div><div style="position:absolute;bottom:120px;left:0;right:0;text-align:center"><div class="small-label">A LIFE WITHOUT AGE LIMITS</div><div class="hero" style="font-size:66px;margin-top:12px">वांग देशुन</div><div class="sub">ILLUSTRATIVE SILHOUETTE · NOT ARCHIVAL PHOTO</div></div></div>';
 case "s03_birth": return '<div class="scene"><div class="panel" style="width:590px;text-align:center"><div class="small-label">CHINA · LIAONING</div><svg viewBox="0 0 520 390" width="100%"><path d="M115 40 L250 18 320 76 390 72 430 140 390 205 345 220 320 310 230 360 165 300 110 230 70 150Z" fill="#16445b" stroke="#6adbd0" stroke-width="5"/><circle cx="285" cy="200" r="13" fill="#ffc857"/><path d="M285 200 L365 135" stroke="#ffc857" stroke-width="4"/><text x="370" y="130" fill="#fff" font-size="23">SHENYANG</text></svg><div class="metric">1936</div><div class="sub">एक नई कहानी की शुरुआत</div></div></div>';
 case "s04_early_work": return '<div class="scene"><div style="font-size:180px">🚌</div><div class="panel" style="position:absolute;bottom:170px;width:570px;text-align:center"><div class="small-label">EARLY WORK</div><div class="hero" style="font-size:62px">टिकट से सफ़र</div><div style="margin-top:28px;display:flex;justify-content:center;gap:14px"><div class="panel" style="padding:18px;color:#ffc857;font-size:28px">TICKET</div><div class="panel" style="padding:18px;color:#fff;font-size:28px">ROUTE</div></div></div></div>';
 case "s05_english_44": return videoScene(s.asset||"assets/stock/study.mp4","ILLUSTRATIVE STUDY FOOTAGE","44 साल","अंग्रेज़ी सीखने की नई शुरुआत");
 case "s06_fitness_50": return videoScene(s.asset||"assets/stock/gym.mp4","ILLUSTRATIVE FITNESS FOOTAGE","50 साल","फिटनेस की शुरुआत");
 case "s07_horse_65": return videoScene(s.asset||"assets/stock/horse.mp4","ILLUSTRATIVE HORSE-RIDING FOOTAGE","65 साल","घुड़सवारी सीखी");
 case "s08_motorcycle_78": return videoScene(s.asset||"assets/stock/motorcycle.mp4","ILLUSTRATIVE MOTORCYCLE FOOTAGE","78 साल","नई रफ़्तार, नया हुनर");
 case "s09_runway_79": return videoScene(s.asset||"assets/stock/runway.mp4","ILLUSTRATIVE RUNWAY FOOTAGE","79 साल","फैशन रनवे पर पहला कदम");
 case "s10_world_watch": return '<div class="scene"><div style="position:absolute;inset:60px;border:2px solid #ffffff22;border-radius:50%"></div><div style="font-size:130px">📸</div><div class="hero" style="font-size:68px;margin-top:30px">दुनिया की नज़रें</div><div class="sub">FLASHES · HEADLINES · ATTENTION</div></div>';
 case "s11_flying_dream": return '<div class="scene"><div style="font-size:170px;transform:rotate(-10deg)">✈️</div><svg viewBox="0 0 560 240" width="100%" style="position:absolute;bottom:180px"><path d="M25 200 Q230 20 525 55" fill="none" stroke="#ffc857" stroke-width="8" stroke-dasharray="14 12"/></svg><div class="hero" style="position:absolute;top:130px;font-size:64px">आसमान का सपना</div></div>';
 case "s12_pilot_training": return '<div class="scene"><div class="panel" style="width:590px"><div class="small-label">FLIGHT TRAINING</div><div style="display:flex;justify-content:space-around;margin:45px 0"><div class="age-ring"><span class="metric" style="font-size:110px">85</span></div></div><div class="hero" style="font-size:54px">सीखने की कोई उम्र नहीं</div><div class="sub">ALTITUDE · HEADING · CONTROL</div></div></div>';
 case "s13_license": return '<div class="scene"><div class="panel" style="width:580px;transform:rotate(-4deg);border:3px solid #f5b544"><div class="small-label">FLIGHT CERTIFICATION</div><div class="hero" style="font-size:62px;margin-top:34px">PILOT</div><div class="hero" style="font-size:62px;color:#ffc857">LICENSE</div><div style="margin:34px auto 0;width:170px;height:170px;border:6px double #ffc857;border-radius:50%;display:grid;place-items:center;color:#ffc857;font:900 38px Arial">2021</div></div></div>';
 case "s14_real_plane": return videoScene(s.asset||"assets/stock/plane_takeoff.mp4","ILLUSTRATIVE AIRCRAFT FOOTAGE","सपना पूरा","हल्का विमान आसमान की ओर");
 case "s15_people_give_up": return '<div class="scene"><div class="panel" style="width:560px;text-align:center"><div class="small-label">THE AGE EXCUSE</div><div class="metric">30</div><div class="hero" style="font-size:62px">और यहीं हार?</div><div class="sub">कैलेंडर नहीं, आपका फैसला मायने रखता है</div></div></div>';
 case "s16_age_excuse": return '<div class="scene"><div style="font-size:120px;color:#ff8066">✕</div><div class="hero" style="font-size:70px">उम्र ≠ बहाना</div><svg viewBox="0 0 560 180" width="100%" style="position:absolute;bottom:180px"><path d="M30 130 H530" stroke="#ffc857" stroke-width="9"/><path d="M480 95 L530 130 480 165" fill="none" stroke="#ffc857" stroke-width="9"/></svg></div>';
 case "s17_start_anytime": return '<div class="scene"><div style="display:grid;grid-template-columns:1fr 1fr;gap:18px;width:590px"><div class="panel" style="text-align:center"><div style="font-size:70px">📖</div><div class="metric" style="font-size:90px">44</div><div class="sub">नई भाषा</div></div><div class="panel" style="text-align:center"><div style="font-size:70px">🏋️</div><div class="metric" style="font-size:90px">50</div><div class="sub">मजबूत शरीर</div></div></div></div>';
 case "s18_new_skills": return '<div class="scene"><div style="width:600px;display:flex;flex-direction:column;gap:18px"><div class="panel" style="display:flex;align-items:center;justify-content:space-between"><span style="font-size:52px">🐎</span><span class="metric" style="font-size:76px">65</span><span class="sub">घुड़सवारी</span></div><div class="panel" style="display:flex;align-items:center;justify-content:space-between"><span style="font-size:52px">🏍️</span><span class="metric" style="font-size:76px">78</span><span class="sub">बाइक</span></div><div class="panel" style="display:flex;align-items:center;justify-content:space-between"><span style="font-size:52px">🚶</span><span class="metric" style="font-size:76px">79</span><span class="sub">नया करियर</span></div></div></div>';
 case "s19_sky": return videoScene(s.asset||"assets/stock/plane_takeoff.mp4","ILLUSTRATIVE AIRCRAFT FOOTAGE","85 साल","आसमान अभी भी खुला है");
 case "s20_message": return '<div class="scene"><div style="position:absolute;bottom:70px;width:100%;height:500px;background:linear-gradient(0deg,#f5b54488,transparent);border-radius:50% 50% 0 0"></div><div class="hero" style="font-size:76px;z-index:2">शुरुआत<br><span style="color:#ffc857">अभी भी</span><br>संभव है</div></div>';
 default: return '<div class="scene"><div class="panel" style="text-align:center;width:590px"><div style="font-size:100px">↗</div><div class="hero" style="font-size:66px">यह कहानी शेयर करें</div><div class="sub">SURAJ SINGH</div></div></div>';
 }
}
function setScene(s,idx){
 currentId=s.id;root.innerHTML=sceneHTML(s);count.textContent=String(idx+1).padStart(2,"0")+" / "+String(segments.length).padStart(2,"0");
 root.style.opacity="0";root.style.transform=idx%2?"translateX(45px) scale(.96)":"translateY(35px) scale(.96)";
}
function activeWord(t){
 let lo=0,hi=words.length-1,found=-1;
 while(lo<=hi){const mid=(lo+hi)>>1;if(words[mid].start<=t){found=mid;lo=mid+1;}else hi=mid-1;}
 if(found>=0&&t<=words[found].end+.12)return found;return -1;
}
function renderCaptions(t){
 const wi=activeWord(t);if(wi<0){captions.innerHTML="";keyword.textContent="";return;}
 const page=Math.floor(wi/5);
 if(page!==lastPage){lastPage=page;const part=words.slice(page*5,page*5+5);captions.innerHTML=part.map((w,j)=>'<span class="cap" data-word="'+(page*5+j)+'">'+esc(w.word)+'</span>').join(" ");}
 captions.querySelectorAll(".cap").forEach(el=>{const n=Number(el.dataset.word);el.classList.toggle("active",n===wi);});
 const w=words[wi];keyword.textContent=w.highlight?w.word.replace(/[।,.!?—-]/g,""):"";
}
function renderAt(t){
 let idx=segments.findIndex((s,i)=>t>=s.start&&(i===segments.length-1||t<segments[i+1].start));if(idx<0)idx=0;
 const seg=segments[idx],p=Math.max(0,Math.min(1,(t-seg.start)/Math.max(.4,seg.duration)));
 drawBg(t,idx);progress.style.width=(Math.min(1,t/total)*100)+"%";
 if(seg.id!==currentId)setScene(seg,idx);
 const e=Math.min(1,Math.max(0,(t-seg.start)/.32));root.style.opacity=String(e);root.style.transform="translateY("+((1-e)*24+Math.sin(t*2)*5)+"px) scale("+(0.97+0.03*e)+")";
 const vid=document.getElementById("video-bg");
 if(vid&&vid.readyState>=1){const target=Math.min(Math.max(0,t-seg.start),Math.max(.1,(vid.duration||1)-.08));if(Math.abs(vid.currentTime-target)>.22){try{vid.currentTime=target;}catch(_){}}}
 renderCaptions(t);
}
const timeline=gsap.timeline({paused:true,onUpdate:()=>renderAt(timeline.time())});timeline.to({}, {duration:total,ease:"none"});
window.__timelines=window.__timelines||{};window.__timelines["wang-deshun-short"]=timeline;renderAt(0);
})();