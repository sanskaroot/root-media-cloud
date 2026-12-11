"use strict";
const fs=require("node:fs");
const path=require("node:path");
const ID=/^[a-z][a-z0-9_-]{2,63}$/;
const WEIGHTS=[100,200,300,400,500,600,700,800,900];
function fail(m){throw new Error(m)}
function record(v){return v!==null&&typeof v==="object"&&!Array.isArray(v)}
function exact(v,allowed,label){for(const k of Object.keys(v))if(!allowed.includes(k))fail(label+": unexpected property "+k)}
function required(v,keys,label){for(const k of keys)if(!Object.prototype.hasOwnProperty.call(v,k))fail(label+": missing "+k)}
function graphemeCount(text,locale){
  if(typeof Intl.Segmenter!=="function")fail("Intl.Segmenter is required for grapheme-safe counting");
  let count=0;for(const _ of new Intl.Segmenter(locale||"hi",{granularity:"grapheme"}).segment(text))count++;return count;
}
function detectScript(text){
  const deva=/\p{Script=Devanagari}/u.test(text),latin=/\p{Script=Latin}/u.test(text);
  return deva&&latin?"Mixed":deva?"Deva":latin?"Latn":"Other";
}
function validateTypography(doc){
  if(!record(doc))fail("typography manifest must be an object");
  exact(doc,["schema_version","kind","fonts","text_blocks"],"manifest");
  required(doc,["schema_version","kind","fonts","text_blocks"],"manifest");
  if(doc.schema_version!=="1.0.0"||doc.kind!=="typography_manifest")fail("unsupported typography manifest contract");
  if(!Array.isArray(doc.fonts)||doc.fonts.length<1||doc.fonts.length>100)fail("fonts must contain 1..100 records");
  const fonts=new Map();
  for(let i=0;i<doc.fonts.length;i++){
    const f=doc.fonts[i],label="font["+i+"]";
    if(!record(f))fail(label+" must be an object");
    const allowed=["font_id","family","source_reference","license_id","script_coverage","weights","rights_review_status","commercial_use","redistribution_allowed"];
    exact(f,allowed,label);required(f,allowed,label);
    if(typeof f.font_id!=="string"||!ID.test(f.font_id))fail(label+": invalid font_id");
    if(fonts.has(f.font_id))fail(label+": duplicate font_id");
    if(typeof f.family!=="string"||!f.family.trim()||f.family.length>120)fail(label+": invalid family");
    if(typeof f.source_reference!=="string"||!f.source_reference.trim()||f.source_reference.length>512)fail(label+": source reference required");
    if(typeof f.license_id!=="string"||!f.license_id.trim()||f.license_id.length>160)fail(label+": license identifier required");
    if(!Array.isArray(f.script_coverage)||f.script_coverage.length<1||new Set(f.script_coverage).size!==f.script_coverage.length||!f.script_coverage.every(x=>["Deva","Latn","Other"].includes(x)))fail(label+": invalid script coverage");
    if(!Array.isArray(f.weights)||f.weights.length<1||new Set(f.weights).size!==f.weights.length||!f.weights.every(x=>WEIGHTS.includes(x)))fail(label+": invalid font weights");
    if(!["pending","approved","rejected"].includes(f.rights_review_status))fail(label+": invalid rights review status");
    if(typeof f.commercial_use!=="boolean"||typeof f.redistribution_allowed!=="boolean")fail(label+": rights flags must be booleans");
    if((f.commercial_use||f.redistribution_allowed)&&f.rights_review_status!=="approved")fail(label+": commercial use and redistribution require approved rights review");
    fonts.set(f.font_id,f);
  }
  if(!Array.isArray(doc.text_blocks)||doc.text_blocks.length<1||doc.text_blocks.length>1000)fail("text_blocks must contain 1..1000 records");
  const ids=new Set();
  for(let i=0;i<doc.text_blocks.length;i++){
    const b=doc.text_blocks[i],label="text_block["+i+"]";
    if(!record(b))fail(label+" must be an object");
    const allowed=["text_id","text","script","font_id","weight","font_size_px","line_height","max_lines","max_graphemes_per_line","alignment","fit_policy","safe_area"];
    exact(b,allowed,label);required(b,allowed,label);
    if(typeof b.text_id!=="string"||!ID.test(b.text_id))fail(label+": invalid text_id");
    if(ids.has(b.text_id))fail(label+": duplicate text_id");ids.add(b.text_id);
    if(typeof b.text!=="string"||b.text.length<1||b.text.length>5000||!b.text.trim())fail(label+": invalid text");
    if(!["Deva","Latn","Mixed","Other"].includes(b.script))fail(label+": invalid script");
    const actual=detectScript(b.text);
    if(actual!==b.script)fail(label+": declared script does not match text content");
    const font=fonts.get(b.font_id);if(!font)fail(label+": unknown font reference");if(font.rights_review_status==="rejected")fail(label+": rejected font cannot be referenced");
    const needed=b.script==="Mixed"?["Deva","Latn"]:[b.script];
    if(!needed.every(s=>font.script_coverage.includes(s)))fail(label+": font does not cover declared script");
    if(!WEIGHTS.includes(b.weight)||!font.weights.includes(b.weight))fail(label+": unsupported font weight");
    if(typeof b.font_size_px!=="number"||!Number.isFinite(b.font_size_px)||b.font_size_px<12||b.font_size_px>96)fail(label+": font_size_px must be 12..96");
    if(typeof b.line_height!=="number"||!Number.isFinite(b.line_height)||b.line_height<1||b.line_height>2.5)fail(label+": line_height must be 1..2.5");
    if(!Number.isInteger(b.max_lines)||b.max_lines<1||b.max_lines>8)fail(label+": max_lines must be 1..8");
    if(!Number.isInteger(b.max_graphemes_per_line)||b.max_graphemes_per_line<8||b.max_graphemes_per_line>80)fail(label+": max_graphemes_per_line must be 8..80");
    const graphemes=graphemeCount(b.text,b.script==="Latn"?"en":"hi");
    const requiredLines=Math.ceil(graphemes/b.max_graphemes_per_line);
    if(requiredLines>b.max_lines)fail(label+": text exceeds grapheme/line bounds");
    if(!["left","center","right"].includes(b.alignment))fail(label+": invalid alignment");
    if(!["shrink","wrap"].includes(b.fit_policy))fail(label+": invalid fit policy");
    const a=b.safe_area;
    if(!record(a))fail(label+": safe_area must be an object");
    exact(a,["x","y","width","height"],label+".safe_area");required(a,["x","y","width","height"],label+".safe_area");
    for(const k of ["x","y","width","height"])if(typeof a[k]!=="number"||!Number.isFinite(a[k]))fail(label+": safe_area values must be finite numbers");
    if(a.x<0||a.y<0||a.width<=0||a.height<=0||a.x+a.width>1||a.y+a.height>1)fail(label+": safe_area must remain within 0..1 bounds");
  }
  return {valid:true,font_count:doc.fonts.length,text_block_count:doc.text_blocks.length,grapheme_counts:doc.text_blocks.map(b=>({text_id:b.text_id,count:graphemeCount(b.text,b.script==="Latn"?"en":"hi")}))};
}
function main(argv){const file=argv[2];if(!file)fail("usage: node validate-typography.js <typography-manifest.json>");const abs=path.resolve(file),doc=JSON.parse(fs.readFileSync(abs,"utf8"));process.stdout.write(JSON.stringify(validateTypography(doc))+"\n")}
if(require.main===module){try{main(process.argv)}catch(e){process.stderr.write(JSON.stringify({valid:false,error:e.message})+"\n");process.exitCode=1}}
module.exports={validateTypography,graphemeCount,detectScript};
