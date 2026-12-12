"use strict";
const fs=require("node:fs");
const path=require("node:path");
const {STYLE_PACKS,SCENE_TYPES,renderSceneHtml}=require("./style-packs");
const fixtures=require("./fixtures/scene-props.v1.json");
const out=process.argv[2]||"/tmp/film-studio-batch4";
fs.mkdirSync(out,{recursive:true});
const tiles=[];
for(const styleId of Object.keys(STYLE_PACKS))for(const type of SCENE_TYPES){
 const html=renderSceneHtml({styleId,type,props:fixtures[type]});
 const file=styleId+"-"+type+".html";
 fs.writeFileSync(path.join(out,file),html);
 tiles.push('<section><h2>'+styleId+' / '+type+'</h2><iframe title="'+type+'" src="'+file+'"></iframe></section>');
}
const sheet='<!doctype html><html><head><meta charset="utf-8"><title>Film Studio visual contact sheet</title><style>body{font-family:sans-serif;background:#ddd;margin:20px}main{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}section{background:white;padding:8px;box-shadow:0 2px 8px #888}h2{font-size:14px;margin:4px 0 8px}iframe{width:100%;aspect-ratio:16/9;border:0}</style></head><body><h1>Film Studio — 2 styles × 8 scenes</h1><main>'+tiles.join("")+'</main></body></html>';
fs.writeFileSync(path.join(out,"contact-sheet.html"),sheet);
fs.writeFileSync(path.join(out,"manifest.json"),JSON.stringify({styles:Object.keys(STYLE_PACKS),sceneTypes:SCENE_TYPES,tiles:tiles.length,canvas:{width:1280,height:720,fps:30}},null,2)+"\n");
