"use strict";
const assert=require("node:assert/strict");
const {validateTypography}=require("./validate-typography");
const valid=require("./fixtures/typography-manifest.v1.json");
let passed=0;
function test(n,f){try{f();passed++;console.log("PASS "+n)}catch(e){console.error("FAIL "+n+": "+e.message);process.exitCode=1}}
function clone(){return JSON.parse(JSON.stringify(valid))}
test("valid Hindi and mixed text blocks",()=>assert.equal(validateTypography(clone()).text_block_count,2));
test("preserves Hindi text exactly",()=>{const d=clone(),s=d.text_blocks[0].text;validateTypography(d);assert.equal(d.text_blocks[0].text,s)});
test("preserves matras and conjunct sequence",()=>{const d=clone();d.text_blocks[0].text="क्षेत्रीय संस्थाएँ";d.text_blocks[0].max_graphemes_per_line=24;validateTypography(d);assert.equal(d.text_blocks[0].text,"क्षेत्रीय संस्थाएँ")});
test("rejects declared script mismatch",()=>{const d=clone();d.text_blocks[0].script="Latn";assert.throws(()=>validateTypography(d),/declared script does not match/)});
test("rejects missing font reference",()=>{const d=clone();d.text_blocks[0].font_id="missing-font";assert.throws(()=>validateTypography(d),/unknown font reference/)});
test("rejects missing Devanagari coverage",()=>{const d=clone();d.fonts[0].script_coverage=["Latn"];assert.throws(()=>validateTypography(d),/font does not cover/)});
test("rejects unsupported weight",()=>{const d=clone();d.text_blocks[0].weight=900;assert.throws(()=>validateTypography(d),/unsupported font weight/)});
test("rejects font size outside bounds",()=>{const d=clone();d.text_blocks[0].font_size_px=120;assert.throws(()=>validateTypography(d),/font_size_px/)});
test("rejects invalid line height",()=>{const d=clone();d.text_blocks[0].line_height=0.5;assert.throws(()=>validateTypography(d),/line_height/)});
test("rejects excessive line count",()=>{const d=clone();d.text_blocks[0].max_lines=0;assert.throws(()=>validateTypography(d),/max_lines/)});
test("rejects grapheme overflow",()=>{const d=clone();d.text_blocks[0].text="क्षेत्रीय संस्थाएँ ".repeat(20);d.text_blocks[0].max_graphemes_per_line=8;d.text_blocks[0].max_lines=1;assert.throws(()=>validateTypography(d),/exceeds grapheme\/line bounds/)});
test("rejects invalid safe area",()=>{const d=clone();d.text_blocks[0].safe_area={x:0.8,y:0.8,width:0.5,height:0.5};assert.throws(()=>validateTypography(d),/safe_area must remain/)});
test("blocks commercial rights while pending",()=>{const d=clone();d.fonts[0].commercial_use=true;assert.throws(()=>validateTypography(d),/require approved rights review/)});
test("rejects duplicate font IDs",()=>{const d=clone();d.fonts.push({...d.fonts[0]});assert.throws(()=>validateTypography(d),/duplicate font_id/)});
test("rejects rejected font references",()=>{const d=clone();d.fonts[0].rights_review_status="rejected";assert.throws(()=>validateTypography(d),/rejected font cannot be referenced/)});
test("rejects unknown properties",()=>{const d=clone();d.text_blocks[0].extra=true;assert.throws(()=>validateTypography(d),/unexpected property/)});
process.stdout.write("RESULT "+passed+"/16 tests passed\n");if(passed!==16)process.exitCode=1;
