const fs=require("node:fs"),os=require("node:os"),path=require("node:path"),cp=require("node:child_process");
const root=__dirname, fixture=path.join(root,"fixtures/shot-manifest.v1.json");
const assets=path.join(__dirname,"../character-background-fixtures/asset-manifest.v1.json");
const base=JSON.parse(fs.readFileSync(fixture,"utf8"));let n=0;
function test(name,mutate,ok=true){const d=fs.mkdtempSync(path.join(os.tmpdir(),"shot-test-"));const p=path.join(d,"m.json");const m=JSON.parse(JSON.stringify(base));mutate(m);fs.writeFileSync(p,JSON.stringify(m));const r=cp.spawnSync(process.execPath,[path.join(root,"validate-shot.js"),p,assets],{encoding:"utf8"});fs.rmSync(d,{recursive:true,force:true});if((r.status===0)!==ok)throw Error(name+": "+r.stderr+r.stdout);console.log("PASS "+name);n++;}
test("valid shot manifest",()=>{});
test("rejects unsupported version",m=>m.schema_version="2.0.0",false);
test("rejects missing scene id",m=>delete m.shots[0].scene_id,false);
test("rejects duplicate shot ids",m=>m.shots[1].shot_id=m.shots[0].shot_id,false);
test("rejects negative start",m=>m.shots[0].start=-1,false);
test("rejects zero duration",m=>m.shots[0].duration=0,false);
test("rejects missing source asset",m=>m.shots[0].source_asset_ids=["not-registered"],false);
test("rejects missing visual asset",m=>m.shots[1].visuals[0].asset_id="not-registered",false);
test("rejects PIP without position",m=>delete m.shots[1].visuals[0].position,false);
test("rejects overlong transition",m=>m.shots[0].visuals[0].duration=4,false);
test("rejects overlapping shot timeline",m=>m.shots[1].start=4,false);
console.log("RESULT "+n+"/"+n+" tests passed");
