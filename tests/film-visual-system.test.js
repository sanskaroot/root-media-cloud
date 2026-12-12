"use strict";
const test=require("node:test");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {STYLE_PACKS,SCENE_TYPES,validateSceneProps,renderSceneHtml}=require("../src/film/visuals/style-packs");
const fixtures=JSON.parse(fs.readFileSync(path.join(__dirname,"../src/film/visuals/fixtures/scene-props.v1.json"),"utf8"));
test("exactly two locked visual style packs",()=>assert.deepEqual(Object.keys(STYLE_PACKS).sort(),["paper-stage","scroll-stone"]));
test("exactly eight locked scene types",()=>assert.equal(SCENE_TYPES.length,8));
test("all 16 style/scene combinations render deterministic Hindi 1280x720 HTML",()=>{
 for(const styleId of Object.keys(STYLE_PACKS)) for(const type of SCENE_TYPES){
  const html=renderSceneHtml({styleId,type,props:fixtures[type]});
  assert.match(html,/width:1280px/);assert.match(html,/height:720px/);assert.match(html,/lang="hi"/);
  assert.match(html,/भारत|कथा|समयरेखा|उद्धरण|आँकड़ा|तुलना|समापन|यात्रा/);
  assert.equal(html,renderSceneHtml({styleId,type,props:fixtures[type]}));
 }
});
test("schema rejects unknown styles, scene types and extra props",()=>{
 assert.throws(()=>renderSceneHtml({styleId:"neon",type:"title-card",props:fixtures["title-card"]}),/style/);
 assert.throws(()=>renderSceneHtml({styleId:"paper-stage",type:"unknown",props:{}}),/scene type/);
 assert.throws(()=>validateSceneProps("title-card",{headline:"ठीक",script:"<script>"}),/unexpected/);
 assert.throws(()=>validateSceneProps("map-pan",{mapAssetId:"x",route:[{x:2,y:0,label:"गलत"},{x:0,y:0,label:"ठीक"}]}),/above maximum/);
});
test("untrusted scene text is HTML escaped",()=>{
 const p={headline:'<script>alert("x")</script>',subtitle:"& नमस्ते"};
 const html=renderSceneHtml({styleId:"paper-stage",type:"title-card",props:p});
 assert.ok(!html.includes("<script>alert"));
 assert.ok(html.includes("&lt;script&gt;"));
 assert.ok(html.includes("&amp; नमस्ते"));
});
