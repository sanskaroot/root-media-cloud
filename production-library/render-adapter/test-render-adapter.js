"use strict";
const assert=require("node:assert/strict");
const crypto=require("node:crypto");
const {buildManifest}=require("../integration/build-manifest");
const {planStoryboard}=require("../storyboard-engine/plan-storyboard");
const {buildHtml,buildSceneHtml,validateManifest,escapeHtml}=require("./manifest-to-hyperframes");
const story={schema_version:"1.0.0",kind:"story",story_id:"jaiib-intro",project_id:"jaiib-course",language:"hi",title:"भारतीय वित्तीय प्रणाली",source:{type:"original",reference:"synthetic-fixture"},chapters:[{chapter_id:"chapter-one",sequence:1,title:"परिचय",narration:["भारत की वित्तीय प्रणाली में अनेक संस्थाएँ शामिल हैं।","यह परिचय है—मात्राओं, विराम-चिह्नों और संयुक्ताक्षरों सहित।"]},{chapter_id:"chapter-two",sequence:2,title:"मुख्य अवधारणाएँ",narration:["बैंकिंग, ऋण और मुद्रा के बीच संबंध समझें।"]}]};
const execution={schema_version:"1.0.0",kind:"execution",assets:[{asset_id:"hindi-title-svg",media_type:"image/svg+xml",sha256:"a".repeat(64),source:"original synthetic fixture",license:"CC0-1.0",commercial_use:true,redistribution_allowed:true}],job:{job_id:"render-job-001",idempotency_key:"batch9-render-test-001",concurrency:1,retry_limit:2,checkpoint:"manifest-validated",approval_required:true},approval:{before_render:true,before_publish:true,publish_approved:false},output:{version:"v1",destination:"artifacts/render/v1.mp4",overwrite_accepted:false}};
const manifest=buildManifest(story,planStoryboard(story),execution);
function reseal(m){const core={...m};delete core.manifest_sha256;m.manifest_sha256=crypto.createHash("sha256").update(JSON.stringify(core),"utf8").digest("hex");return m;}
let passed=0;function test(n,f){try{f();passed++;process.stdout.write("PASS "+n+"
")}catch(e){process.stderr.write("FAIL "+n+": "+e.message+"
");process.exitCode=1}}
test("generates one HyperFrames clip per manifest scene",()=>{const h=buildHtml(manifest);assert.equal((h.match(/class="clip scene"/g)||[]).length,3)});
test("preserves Hindi matras and conjuncts in scene composition",()=>{const h=buildSceneHtml(manifest,manifest.scenes[1],1,{scene_count:3});assert.ok(h.includes("मात्राओं, विराम-चिह्नों और संयुक्ताक्षरों"))});
test("escapes HTML metacharacters",()=>{assert.equal(escapeHtml("<script>&\"'"),"&lt;script&gt;&amp;&quot;&#39;")});
test("escapes hostile text before HTML insertion",()=>{const m=reseal(JSON.parse(JSON.stringify(manifest)));m.title="<img src=x>";m.scenes[0].on_screen_text=["<img src=x>"];m.scenes[0].narration_text="<script>alert(1)</script>";reseal(m);const h=buildSceneHtml(m,m.scenes[0],0,{scene_count:3});assert.ok(h.includes("&lt;script&gt;"));assert.ok(h.includes("&lt;img src=x&gt;"));assert.ok(!h.includes("<script>alert"));assert.ok(!h.includes("<img src=x>"))});
test("declares project-packaged Noto Sans Devanagari font face",()=>{const h=buildHtml(manifest);assert.ok(h.includes("@font-face"));assert.ok(h.includes("capture/assets/fonts/NotoSansDevanagari-Regular.woff2"))});
test("retains 1280x720 root composition metadata",()=>{const h=buildHtml(manifest);assert.ok(h.includes('data-width="1280"'));assert.ok(h.includes('data-height="720"'))});
test("registers the root GSAP timeline",()=>{const h=buildHtml(manifest);assert.ok(h.includes('window.__timelines["root"]=gsap.timeline({paused:true})'))});
test("preserves ordered scene timing",()=>{const h=buildHtml(manifest);assert.ok(h.includes('data-start="0"'));assert.ok(h.includes('data-start="5"'));assert.ok(h.includes('data-start="10"'))});
test("uses supported clip ownership class",()=>{assert.ok(buildHtml(manifest).includes('class="clip scene"'))});
test("mounts each scene as a separate sub-composition",()=>{const h=buildHtml(manifest);assert.ok(h.includes('data-composition-src="compositions/scene-0.html"'));assert.ok(h.includes('data-composition-src="compositions/scene-2.html"'))});
test("sub-composition registers its own GSAP timeline",()=>{const h=buildSceneHtml(manifest,manifest.scenes[0],0,{scene_count:3});assert.ok(h.includes('data-composition-id="scene-0"'));assert.ok(h.includes('window.__timelines["scene-0"]'));assert.ok(h.includes("power2.out"));assert.ok(h.includes("autoAlpha:0.85,y:28"))});
test("deterministic root and scene HTML for same manifest",()=>{const a=buildHtml(manifest),b=buildHtml(manifest);const sa=buildSceneHtml(manifest,manifest.scenes[0],0,{scene_count:3});const sb=buildSceneHtml(manifest,manifest.scenes[0],0,{scene_count:3});assert.equal(a,b);assert.equal(sa,sb);assert.equal(crypto.createHash("sha256").update(a+sa).digest("hex"),crypto.createHash("sha256").update(b+sb).digest("hex"))});
test("rejects corrupted manifest digest",()=>{const m=JSON.parse(JSON.stringify(manifest));m.title="tampered";assert.throws(()=>validateManifest(m),/SHA-256 mismatch/)});
test("rejects non-contiguous scene order",()=>{const m=JSON.parse(JSON.stringify(manifest));m.scenes[1].sequence=9;reseal(m);assert.throws(()=>validateManifest(m),/contiguous/)});
test("rejects missing narration",()=>{const m=JSON.parse(JSON.stringify(manifest));m.scenes[0].narration_text="";reseal(m);assert.throws(()=>validateManifest(m),/narration text missing/)});
test("rejects unapproved render or enabled publication",()=>{const m=JSON.parse(JSON.stringify(manifest));m.publication.enabled=true;reseal(m);assert.throws(()=>validateManifest(m),/approval or publication gate/)});
test("accepts the canonical 30fps profile",()=>{assert.equal(validateManifest(manifest).scene_count,3);assert.equal(manifest.profile.fps,30)});
test("rejects legacy 24fps profile",()=>{const m=JSON.parse(JSON.stringify(manifest));m.profile.fps=24;reseal(m);assert.throws(()=>validateManifest(m),/render profile/)});
test("rejects malformed frame-rate profile",()=>{for(const fps of [0,29.97,"30",61]){const m=JSON.parse(JSON.stringify(manifest));m.profile.fps=fps;reseal(m);assert.throws(()=>validateManifest(m),/render profile/)}});
test("rejects unsupported resolution profile",()=>{const m=JSON.parse(JSON.stringify(manifest));m.profile.width=1920;reseal(m);assert.throws(()=>validateManifest(m),/render profile/)});
process.stdout.write("RESULT "+passed+"/20 tests passed
");if(passed!==20)process.exitCode=1;
