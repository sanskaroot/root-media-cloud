(function(){
"use strict";
const D=JSON.parse((function(){const x=new XMLHttpRequest();x.open("GET","reel_data.json",false);x.send(null);return x.responseText;})());
const S=D.segments,F=D.fruits,T=D.total_duration;
const stage=document.getElementById("stage"),name=document.getElementById("name"),spell=document.getElementById("spell"),hindi=document.getElementById("hindi"),art=document.getElementById("art"),caption=document.getElementById("caption"),count=document.getElementById("count"),demo=document.getElementById("demo");
let last=-1,lastMode="";
function renderAt(t){
 let idx=0;for(let i=0;i<S.length;i++){if(t>=S[i].start)idx=i;}
 const seg=S[idx],p=Math.max(0,Math.min(1,(t-seg.start)/Math.max(.2,seg.duration)));
 const fi=seg.fruit;
 if(fi===null||fi===undefined){
  name.textContent=idx===0?"20 Fruits": "शाबाश बच्चों!";
  spell.textContent=idx===0?"ENGLISH + HINDI":"YOU DID IT!";
  hindi.textContent=idx===0?"चलो सीखना शुरू करें!":"मिलते हैं अगले पाठ में!";
  art.innerHTML='<svg viewBox="0 0 500 420" width="600"><circle cx="250" cy="210" r="155" fill="#FFE08A"/><path d="M160 220 Q250 80 340 220" fill="none" stroke="#E89B22" stroke-width="20" stroke-linecap="round"/><circle cx="200" cy="200" r="12" fill="#754B35"/><circle cx="300" cy="200" r="12" fill="#754B35"/><path d="M205 260 Q250 300 295 260" fill="none" stroke="#754B35" stroke-width="12" stroke-linecap="round"/></svg>';
  caption.textContent=seg.text;
  count.textContent=idx===0?"WELCOME":"GREAT JOB!";
  demo.style.display="none";
  return;
 }
 const f=F[fi],mode=p<.53?"board":"demo";
 if(last!==fi||lastMode!==mode){
  last=fi;lastMode=mode;
  name.textContent=f.name;
  spell.textContent=f.spelling;
  hindi.textContent=f.hindi;
  art.innerHTML=f.svg;
  count.textContent=String(fi+1).padStart(2,"0")+" / 20";
  demo.style.display=mode==="demo"?"block":"none";
  demo.textContent=mode==="demo"?"REAL FRUIT • "+f.name.toUpperCase():"LOOK • SAY • REMEMBER";
 }
 const scale=1+Math.sin(p*Math.PI*2)*.025;
 art.style.transform="translateY("+(-Math.sin(p*Math.PI*2)*12).toFixed(1)+"px) scale("+scale.toFixed(3)+")";
 stage.style.background=mode==="board"?"linear-gradient(135deg,#fffef9,#f4f9ff)":"linear-gradient(135deg,#fff8e8,#f0fff4)";
 caption.textContent=mode==="board"?f.name+" — "+f.hindi:"This is "+f.name+". "+f.hindi+"!";
 name.style.opacity=spell.style.opacity=hindi.style.opacity=String(Math.min(1,p*4+.1));
}
const master=gsap.timeline({paused:true,onUpdate:function(){renderAt(master.time());}});
master.to({}, {duration:T,ease:"none"});
window.__timelines=window.__timelines||{};
window.__timelines["meta-muse-v7-4"]=master;
renderAt(0);
})();