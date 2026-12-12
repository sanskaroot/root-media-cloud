const test=require("node:test");const assert=require("node:assert/strict");const fs=require("node:fs");const path=require("node:path");const os=require("node:os");
const {exportSources,exportOutline,exportDerived}=require("../src/film/export-derived");
const film=()=>JSON.parse(fs.readFileSync(path.join(__dirname,"../films/fixtures/film.valid.json"),"utf8"));
test("sources export is stable and derived only from canonical film data",()=>{const f=film();assert.equal(JSON.stringify(exportSources(f)),JSON.stringify(exportSources(f)));assert.equal(exportSources(f).sources.length,5);});
test("outline markdown export is deterministic",()=>{const f=film();assert.equal(exportOutline(f),exportOutline(f));assert.match(exportOutline(f),/# पिरामिड कैसे बने\?/);});
test("export CLI writes both derived projections",()=>{const dir=fs.mkdtempSync(path.join(os.tmpdir(),"film-export-"));exportDerived(film(),dir);assert.ok(fs.existsSync(path.join(dir,"sources.json")));assert.ok(fs.existsSync(path.join(dir,"outline.md")));fs.rmSync(dir,{recursive:true,force:true});});
