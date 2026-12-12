"use strict";
const fs=require("node:fs");
const path=require("node:path");
const STYLE_PACKS={
"paper-stage":{id:"paper-stage",label:"Paper Stage",tokens:{bg:"#ead7b4",surface:"#fff4dc",ink:"#3f2818",muted:"#806044",accent:"#c98524",line:"#bd8b4f"},texture:"paper"},
"scroll-stone":{id:"scroll-stone",label:"Scroll Stone",tokens:{bg:"#28221d",surface:"#49382a",ink:"#fff0d2",muted:"#d1b58b",accent:"#e2ad57",line:"#b98b4c"},texture:"stone"}
};
const SCENE_TYPES=["title-card","narration-still","map-pan","timeline","quote-card","stat-counter","compare-split","outro-card"];
const SCHEMA_DIR=path.resolve(__dirname,"../../../schema/scene-types");
const esc=s=>String(s).replace(/[&<>"\']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","\'":"&#39;"}[c]));
function check(schema,value,label){
 if(schema.enum){if(!schema.enum.includes(value))throw Error(label+" invalid enum");return;}
 if(schema.type==="object"){if(!value||typeof value!=="object"||Array.isArray(value))throw Error(label+" must be object");
  if(schema.additionalProperties===false)for(const k of Object.keys(value))if(!Object.prototype.hasOwnProperty.call(schema.properties||{},k))throw Error(label+" unexpected "+k);
  for(const k of schema.required||[])if(!(k in value))throw Error(label+" missing "+k);
  for(const k of Object.keys(schema.properties||{}))if(k in value)check(schema.properties[k],value[k],label+"."+k);return;}
 if(schema.type==="array"){if(!Array.isArray(value))throw Error(label+" must be array");if(schema.minItems&&value.length<schema.minItems)throw Error(label+" too few items");if(schema.maxItems&&value.length>schema.maxItems)throw Error(label+" too many items");if(schema.items)value.forEach((v,i)=>check(schema.items,v,label+"["+i+"]"));return;}
 if(schema.type==="string"){if(typeof value!=="string")throw Error(label+" must be string");if(schema.minLength&&value.length<schema.minLength)throw Error(label+" too short");if(schema.maxLength&&value.length>schema.maxLength)throw Error(label+" too long");return;}
 if(schema.type==="number"){if(typeof value!=="number"||!Number.isFinite(value))throw Error(label+" must be finite number");if(schema.minimum!==undefined&&value<schema.minimum)throw Error(label+" below minimum");if(schema.maximum!==undefined&&value>schema.maximum)throw Error(label+" above maximum");return;}
 throw Error(label+" unsupported schema type");
}
function validateSceneProps(type,props){if(!SCENE_TYPES.includes(type))throw Error("unsupported scene type");const s=JSON.parse(fs.readFileSync(path.join(SCHEMA_DIR,type+".schema.json"),"utf8"));check(s,props,type);return true;}
function sceneMarkup(type,p){
 switch(type){
 case "title-card":return '<div class="eyebrow">'+esc(p.chapterLabel||"विशेष प्रस्तुति")+'</div><h1>'+esc(p.headline)+'</h1><p>'+esc(p.subtitle||"")+'</p>';
 case "narration-still":return '<div class="eyebrow">कथा-दृश्य</div><div class="still motion-'+esc(p.motion)+'" data-asset-id="'+esc(p.assetId)+'"></div>';
 case "map-pan":return '<div class="eyebrow">यात्रा और स्थान</div><svg viewBox="0 0 1000 420"><polyline fill="none" stroke="var(--accent)" stroke-width="8" points="'+p.route.map(r=>(r.x*1000)+","+(r.y*420)).join(" ")+'"/>'+p.route.map(r=>'<circle cx="'+(r.x*1000)+'" cy="'+(r.y*420)+'" r="12"/><text x="'+(r.x*1000+16)+'" y="'+(r.y*420-12)+'">'+esc(r.label)+'</text>').join("")+'</svg>';
 case "timeline":return '<div class="eyebrow">समयरेखा</div><div class="timeline">'+p.events.map(e=>'<article><b>'+esc(e.dateLabel)+'</b><p>'+esc(e.label)+'</p></article>').join("")+'</div>';
 case "quote-card":return '<div class="eyebrow">उद्धरण</div><blockquote>'+esc(p.quote)+'</blockquote><p>'+esc(p.attribution)+'</p>';
 case "stat-counter":return '<div class="eyebrow">महत्त्वपूर्ण आँकड़ा</div><strong class="number">'+esc(p.value)+'</strong><p>'+esc(p.unit)+" · "+esc(p.label)+'</p>';
 case "compare-split":return '<div class="eyebrow">तुलना</div><div class="split"><article><h2>'+esc(p.left.title)+'</h2><p>'+esc(p.left.body)+'</p></article><article><h2>'+esc(p.right.title)+'</h2><p>'+esc(p.right.body)+'</p></article></div>';
 case "outro-card":return '<div class="eyebrow">समापन</div><h1>'+esc(p.message)+'</h1><p>'+esc(p.nextTopic||"")+"</p><small>"+esc(p.brandMark||"")+"</small>";
 default:throw Error("unsupported scene type");
 }
}
function renderSceneHtml(input){const style=STYLE_PACKS[input.styleId];if(!style)throw Error("unsupported style pack");validateSceneProps(input.type,input.props);
 const css="*{box-sizing:border-box}html,body{margin:0;width:1280px;height:720px;overflow:hidden;font-family:'Noto Sans Devanagari','Noto Serif Devanagari',serif;background:"+style.tokens.bg+";color:"+style.tokens.ink+"}.stage{width:1280px;height:720px;padding:72px 88px;background:"+style.tokens.bg+"}.panel{height:100%;padding:64px;border:3px solid "+style.tokens.line+";border-radius:"+(style.texture==="paper"?"26px":"12px")+";background:"+style.tokens.surface+";box-shadow:0 20px 55px rgba(0,0,0,.2)}.eyebrow{font-size:24px;color:"+style.tokens.muted+";margin-bottom:28px}h1{font-size:64px;line-height:1.25;margin:0 0 24px}p{font-size:32px;color:"+style.tokens.muted+"}blockquote{font-size:48px;font-weight:bold}.number{font-size:120px;color:"+style.tokens.accent+"}.split{display:grid;grid-template-columns:1fr 1fr;gap:28px}.split article,.timeline article{padding:28px;border:1px solid "+style.tokens.line+";border-radius:16px}.timeline{display:flex;gap:20px;margin-top:70px}.timeline article{flex:1}.still{height:430px;border-radius:20px;background:linear-gradient(145deg,"+style.tokens.muted+","+style.tokens.accent+")}.motion-ken-burns-in{animation:zoom 8s ease-in-out infinite alternate}.motion-ken-burns-out{animation:zoomout 8s ease-in-out infinite alternate}.motion-pan-left{animation:left 8s ease-in-out infinite alternate}.motion-pan-right{animation:right 8s ease-in-out infinite alternate}svg{width:100%;height:420px}svg circle{fill:"+style.tokens.accent+"}svg text{font-size:24px;fill:"+style.tokens.ink+"}@keyframes zoom{to{transform:scale(1.08)}}@keyframes zoomout{from{transform:scale(1.08)}to{transform:scale(1)}}@keyframes left{to{transform:translateX(-3%)}}@keyframes right{to{transform:translateX(3%)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}";
 return "<!doctype html><html lang=\"hi\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=1280,height=720\"><style>"+css+"</style></head><body><main class=\"stage\"><section class=\"panel\" data-style=\""+input.styleId+"\" data-scene-type=\""+input.type+"\">"+sceneMarkup(input.type,input.props)+"</section></main></body></html>\\n";
}
module.exports={STYLE_PACKS,SCENE_TYPES,validateSceneProps,renderSceneHtml,sceneMarkup,escapeHtml:esc};
