"use strict";
const fs=require("node:fs");
const path=require("node:path");
const crypto=require("node:crypto");
function fail(m){throw new Error(m);}
function escapeHtml(value){return String(value).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;");}
function validateManifest(m){
 if(!m||typeof m!=="object"||m.kind!=="render_manifest"||m.schema_version!=="1.0.0")fail("unsupported render manifest");
 if(!Array.isArray(m.scenes)||m.scenes.length<1||m.scenes.length>500)fail("invalid scene list");
 if(m.profile?.width!==1280||m.profile?.height!==720||m.profile?.fps!==30||m.profile?.video_codec!=="h264"||m.profile?.pixel_format!=="yuv420p")fail("unsupported render profile");
 if(m.final_renderer!=="ffmpeg"||m.audio_policy!=="external-asset-only-no-tts")fail("renderer/audio ownership mismatch");
 if(m.approvals?.before_render!==true||m.approvals?.render_approved!==true||m.publication?.enabled!==false)fail("render approval or publication gate invalid");
 const core={...m};delete core.manifest_sha256;
 const digest=crypto.createHash("sha256").update(JSON.stringify(core),"utf8").digest("hex");
 if(digest!==m.manifest_sha256)fail("manifest SHA-256 mismatch");
 let total=0;
 m.scenes.forEach((s,i)=>{
  if(!s||typeof s.scene_id!=="string"||!/^[a-z][a-z0-9_-]{2,63}$/.test(s.scene_id))fail("invalid scene_id");
  if(s.sequence!==i+1)fail("scene order must be contiguous");
  if(!Number.isInteger(s.duration_seconds)||s.duration_seconds<5||s.duration_seconds>20)fail("scene duration out of bounds");
  if(typeof s.narration_text!=="string"||!s.narration_text.trim())fail("scene narration text missing");
  if(!Array.isArray(s.on_screen_text)||!s.on_screen_text.every(x=>typeof x==="string"))fail("invalid on-screen text");
  total+=s.duration_seconds;
 });
 if(total>3600)fail("total duration exceeds limit");
 return {scene_count:m.scenes.length,total_duration_seconds:total};
}
function buildSceneHtml(m,s,index,summary){
 const sceneId="scene-"+index;
 const title=s.on_screen_text.length?s.on_screen_text[0]:m.title;
 const visual=s.visual_intent==="chapter_opening"?"नई शुरुआत":"मुख्य अवधारणा";
 return '<template id="'+sceneId+'-template">\n'+
 '<div data-composition-id="'+sceneId+'" data-width="1280" data-height="720">\n'+
 '<div class="scene-card"><div class="eyebrow">अध्याय '+(index+1)+' / '+summary.scene_count+'</div><h1 class="headline">'+escapeHtml(title)+'</h1><p class="narration">'+escapeHtml(s.narration_text)+'</p><div class="scene-mark">'+visual+'</div></div>\n'+
 '<script>const tl=gsap.timeline({paused:true});const card=\'[data-composition-id="'+sceneId+'"] .scene-card\';tl.fromTo(card,{autoAlpha:0.85,y:28},{autoAlpha:1,y:0,duration:0.65,ease:"power2.out"});tl.to(card,{autoAlpha:0,y:-16,duration:0.45,ease:"power1.in"},'+Math.max(0.7,s.duration_seconds-0.45)+');window.__timelines["'+sceneId+'"]=tl;</script>\n'+
 '</div>\n</template>\n';
}
function buildHtml(m){
 const summary=validateManifest(m);
 let cursor=0;
 const clips=m.scenes.map((s,i)=>{
  const start=cursor;cursor+=s.duration_seconds;
  const id="scene-"+i;
  return '<div class="clip scene" id="'+id+'" data-composition-id="'+id+'" data-composition-src="compositions/'+id+'.html" data-start="'+start+'" data-duration="'+s.duration_seconds+'" data-playback-start="0" data-track-index="0"></div>';
 }).join("\n");
 return '<!doctype html>\n<html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=1280,height=720,initial-scale=1"><title>'+escapeHtml(m.title)+'</title><style>@font-face{font-family:"Noto Sans Devanagari";src:url("capture/assets/fonts/NotoSansDevanagari-Regular.woff2") format("woff2");font-style:normal;font-weight:400;font-display:swap}*{box-sizing:border-box}html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#24180f;color:#fff4dc;font-family:"Noto Sans Devanagari",sans-serif}#root{position:relative;width:1280px;height:720px;overflow:hidden;background:linear-gradient(140deg,#281b12,#744526 58%,#c88a43)}.scene-card{width:1040px;min-height:440px;margin:140px auto 0;padding:64px 78px;border:3px solid #e7b66b;border-radius:32px;background:rgba(42,25,15,.88);box-shadow:0 24px 60px rgba(0,0,0,.25)}.eyebrow{font-size:26px;color:#f4c87c;margin-bottom:34px}.headline{font-size:62px;line-height:1.35;margin:0 0 32px;color:#fff4dc}.narration{font-size:34px;line-height:1.6;color:#ffe0ad;margin:0}.scene-mark{font-size:22px;color:#e7b66b;margin-top:34px}</style><script src="./node_modules/gsap/dist/gsap.min.js"></script><script>window.__timelines=window.__timelines||{};window.__timelines["root"]=gsap.timeline({paused:true});</script></head><body><main id="root" data-composition-id="root" data-start="0" data-width="1280" data-height="720" data-duration="'+summary.total_duration_seconds+'">'+clips+'</main></body></html>\n';
}
function main(argv){
 if(argv.length<4)fail("usage: node manifest-to-hyperframes.js <manifest.json> <output-dir>");
 const m=JSON.parse(fs.readFileSync(argv[2],"utf8"));
 const summary=validateManifest(m);
 const out=argv[3];
 const html=buildHtml(m);
 const compositionDir=path.join(out,"compositions");
 fs.mkdirSync(compositionDir,{recursive:true});
 fs.writeFileSync(path.join(out,"index.html"),html,"utf8");
 m.scenes.forEach((scene,index)=>fs.writeFileSync(path.join(compositionDir,"scene-"+index+".html"),buildSceneHtml(m,scene,index,summary),"utf8"));
 process.stdout.write(JSON.stringify({valid:true,scene_count:m.scenes.length,manifest_sha256:m.manifest_sha256,html_sha256:crypto.createHash("sha256").update(html).digest("hex"),composition_files:m.scenes.length})+"\n");
}
if(require.main===module){try{main(process.argv)}catch(e){process.stderr.write(JSON.stringify({valid:false,error:e.message})+"\n");process.exitCode=1;}}
module.exports={buildHtml,buildSceneHtml,validateManifest,escapeHtml};
