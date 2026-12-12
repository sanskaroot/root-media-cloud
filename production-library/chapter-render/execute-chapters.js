"use strict";
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const { execFileSync, spawnSync } = require("node:child_process");
const { buildChapterPlan, classifyChapterWork, assertImmutableOutput, aggregateChapterReceipts } = require("../../src/render/chapter-pipeline");
const { planStoryboard } = require("../storyboard-engine/plan-storyboard");
const { buildManifest } = require("../integration/build-manifest");

const ROOT_DEFAULT = "/tmp/batch5";
const STORY_FILE = path.join(__dirname, "../story-engine/fixtures/valid-hindi-story.json");
const EXECUTION_FILE = path.join(__dirname, "../integration/fixtures/execution.v1.json");
const PROFILE = { width:1280, height:720, fps:30, videoCodec:"h264", pixelFormat:"yuv420p" };
const RENDERER_VERSION = "hyperframes@0.10.18+ffmpeg";
function fail(message) { throw new Error(message); }
function sha256(value) { return crypto.createHash("sha256").update(value).digest("hex"); }
function hashFile(file) { return sha256(fs.readFileSync(file)); }
function safeInside(root, relative) {
  if (typeof relative !== "string" || !relative || path.isAbsolute(relative) || relative.includes("\\") || relative.split("/").some(x => !x || x === "." || x === "..")) fail("unsafe relative path");
  const absolute = path.resolve(root, relative);
  const rel = path.relative(root, absolute);
  if (!rel || rel.startsWith("..") || path.isAbsolute(rel)) fail("output path escapes isolated root");
  return absolute;
}
function run(command, args, options={}) {
  return execFileSync(command, args, { stdio:"inherit", timeout: 8*60*1000, maxBuffer: 8*1024*1024, ...options });
}
function probe(file) {
  const raw = execFileSync("ffprobe", ["-v","error","-show_entries","format=duration,size","-show_entries","stream=codec_name,codec_type,width,height,r_frame_rate,pix_fmt,duration","-of","json",file], { encoding:"utf8", timeout:30000 });
  return JSON.parse(raw);
}
function verifyProbe(data, expectedDuration) {
  const video = (data.streams || []).find(x => x.codec_type === "video");
  const audio = (data.streams || []).find(x => x.codec_type === "audio");
  const duration = Number(data.format?.duration || 0);
  const vd = Number(video?.duration || duration);
  const ad = Number(audio?.duration || 0);
  const checks = {
    duration_positive: duration > 0,
    video_h264: video?.codec_name === "h264",
    resolution_1280x720: video?.width === 1280 && video?.height === 720,
    fps_30: video?.r_frame_rate === "30/1",
    pixel_format_yuv420p: video?.pix_fmt === "yuv420p",
    audio_aac: audio?.codec_name === "aac",
    av_duration_aligned: Math.abs(vd-ad) <= 0.15,
    expected_duration: expectedDuration == null || Math.abs(duration-expectedDuration) <= 0.15,
    output_nonempty: Number(data.format?.size || 0) > 20000
  };
  if (Object.values(checks).some(v => !v)) fail("ffprobe/QC failed: " + JSON.stringify(checks));
  return { durationSeconds:duration, videoDurationSeconds:vd, audioDurationSeconds:ad, sizeBytes:Number(data.format.size), checks };
}
function syntheticStillHash(chapterId, sceneId) {
  return sha256("SYNTHETIC-ONLY-APPROVED-STILL-FIXTURE:" + chapterId + ":" + sceneId);
}
function makePlan(story) {
  const filmId = "film-studio-fixture";
  const filmRevision = 1;
  const sceneIds = story.chapters.map(c => c.narration.map((_,i) => "scene-" + String(c.sequence).padStart(3,"0") + "-" + String(i+1).padStart(3,"0")));
  return buildChapterPlan({
    schemaVersion:1, filmId, filmRevision, filmContentSha256:sha256(JSON.stringify(story)),
    gate3Approved:true, profile:PROFILE, rendererVersion:RENDERER_VERSION,
    chapters:story.chapters.map((chapter,index)=>({
      chapterId:chapter.chapter_id, sequence:index+1, sceneIds:sceneIds[index],
      stillSha256:sceneIds[index].map(id=>syntheticStillHash(chapter.chapter_id,id)), voiceSha256:[]
    }))
  });
}
function chapterStory(story, chapter) {
  return { ...story, story_id:story.story_id + "-" + chapter.chapter_id, chapters:[{...chapter,sequence:1}] };
}
function createProject(story, execution, chapter, workDir) {
  const one = chapterStory(story, chapter);
  const board = planStoryboard(one);
  const exec = JSON.parse(JSON.stringify(execution));
  exec.job.job_id = "job-" + chapter.chapter_id;
  exec.job.idempotency_key = sha256(story.story_id + ":" + chapter.chapter_id + ":batch5").slice(0,32);
  exec.job.checkpoint = "chapter-" + chapter.chapter_id;
  exec.output = { version:"batch5", destination:"chapters/" + chapter.chapter_id + ".mp4", overwrite_accepted:false };
  const manifest = buildManifest(one, board, exec);
  const manifestPath = path.join(workDir, "manifest.json");
  fs.mkdirSync(workDir,{recursive:true});
  fs.writeFileSync(manifestPath,JSON.stringify(manifest,null,2)+"\n");
  const projectDir = path.join(workDir,"hyperframes-project");
  run(process.execPath,[path.join(__dirname,"../render-adapter/manifest-to-hyperframes.js"),manifestPath,projectDir]);
  run("npm",["install","--prefix",projectDir,"--no-save","--no-package-lock","gsap@3.14.2"]);
  const font = execFileSync("fc-match",["-f","%{file}","Noto Sans Devanagari"],{encoding:"utf8"}).trim();
  if (!font || !fs.existsSync(font)) fail("Noto Sans Devanagari font is unavailable");
  const fontDir=path.join(projectDir,"capture/assets/fonts");
  fs.mkdirSync(fontDir,{recursive:true});
  fs.copyFileSync(font,path.join(fontDir,"NotoSansDevanagari-Regular.ttf"));
  run("woff2_compress",[path.join(fontDir,"NotoSansDevanagari-Regular.ttf")]);
  const license="/usr/share/doc/fonts-noto-core/copyright";
  if (fs.existsSync(license)) fs.copyFileSync(license,path.join(fontDir,"Noto-Fonts-LICENSE.txt"));
  const env={...process.env,HYPERFRAMES_NO_UPDATE_CHECK:"1",HYPERFRAMES_SKIP_SKILLS:"1",DO_NOT_TRACK:"1"};
  run("npx",["--yes","hyperframes@0.10.18","lint",projectDir],{env});
  const silent=path.join(workDir,"chapter-silent.mp4");
  run("npx",["--yes","hyperframes@0.10.18","render",projectDir,"--output",silent,"--fps","30","--quality","draft","--workers","1"],{env});
  const duration=board.total_duration_seconds;
  const output=path.join(workDir,"chapter.mp4");
  run("ffmpeg",["-y","-v","error","-i",silent,"-f","lavfi","-i","sine=frequency=440:sample_rate=48000:duration="+duration,"-t",String(duration),"-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-shortest",output]);
  const qc=verifyProbe(probe(output),duration);
  return { output, qc, duration };
}
function readJson(file, fallback) { try { return JSON.parse(fs.readFileSync(file,"utf8")); } catch { return fallback; } }
function writeJson(file, value) { fs.mkdirSync(path.dirname(file),{recursive:true}); fs.writeFileSync(file,JSON.stringify(value,null,2)+"\n"); }
function concatFinal(root, plan, receipts) {
  const aggregate=aggregateChapterReceipts(plan,receipts);
  const files=aggregate.ordered.map(x=>safeInside(root,x.outputPath));
  const list=path.join(root,"concat-list.txt");
  fs.writeFileSync(list,files.map(x=>"file '"+x.replace(/'/g,"'\\''")+"'").join("\n")+"\n");
  const output=path.join(root,"final-film.mp4");
  if (fs.existsSync(output)) fail("accepted final output is immutable; use a new isolated run directory");
  run("ffmpeg",["-v","error","-f","concat","-safe","0","-i",list,"-c","copy",output]);
  const expected=receipts.reduce((n,r)=>n+r.durationSeconds,0);
  const qc=verifyProbe(probe(output),expected);
  const scan=spawnSync("ffmpeg",["-hide_banner","-i",output,"-vf","blackdetect=d=0.20:pix_th=0.10","-an","-f","null","-"],{encoding:"utf8",stdio:["ignore","pipe","pipe"],timeout:60000});
  if(scan.error||scan.status!==0) fail("black-frame scan failed: "+(scan.error?.message||scan.stderr));
  const blackEvents=scan.stderr.split("\n").filter(x=>x.includes("black_start:"));
  if (blackEvents.length) fail("black-frame events detected: "+blackEvents.join("; "));
  return { path:output, sha256:hashFile(output), qc, blackFrameEvents:blackEvents, chapterCount:aggregate.chapterCount };
}
function main(argv) {
  const rootArg=argv.includes("--root")?argv[argv.indexOf("--root")+1]:ROOT_DEFAULT;
  const root=path.resolve(rootArg);
  const failIndex=argv.indexOf("--fail-once");
  const failOnce=failIndex>=0?argv[failIndex+1]:null;
  fs.mkdirSync(root,{recursive:true});
  const story=JSON.parse(fs.readFileSync(STORY_FILE,"utf8"));
  const execution=JSON.parse(fs.readFileSync(EXECUTION_FILE,"utf8"));
  const plan=makePlan(story);
  const receiptsDir=path.join(root,"receipts");
  const outputHashes={};
  const existing=plan.chapters.map(ch=>{
    const receipt=readJson(path.join(receiptsDir,ch.chapterId+".json"),null);
    const output=safeInside(root,ch.outputPath);
    if (fs.existsSync(output)) outputHashes[ch.outputPath]=hashFile(output);
    return receipt;
  }).filter(Boolean);
  const work=classifyChapterWork(plan,existing,outputHashes);
  const accepted=[];
  for (const chapterPlan of plan.chapters) {
    const chapter=story.chapters.find(x=>x.chapter_id===chapterPlan.chapterId);
    const receiptPath=path.join(receiptsDir,chapterPlan.chapterId+".json");
    const old=readJson(receiptPath,null);
    const output=safeInside(root,chapterPlan.outputPath);
    const actual=fs.existsSync(output)?hashFile(output):null;
    const reusable=old&&old.status==="accepted"&&old.inputFingerprint===chapterPlan.inputFingerprint&&old.outputSha256===actual;
    if (reusable) {
      accepted.push(old);
      process.stdout.write("REUSE_ACCEPTED "+chapterPlan.chapterId+" "+old.outputSha256+"\n");
      continue;
    }
    assertImmutableOutput(old,chapterPlan.inputFingerprint);
    if (fs.existsSync(output)) fail("unreceipted chapter output exists; refusing to overwrite: "+chapterPlan.chapterId);
    if (failOnce===chapterPlan.chapterId) {
      const marker=path.join(root,"failure-injection",chapterPlan.chapterId+".failed-once.json");
      if (!fs.existsSync(marker)) {
        writeJson(marker,{chapterId:chapterPlan.chapterId,reason:"controlled one-time failure before render",timestamp:"synthetic-ci"});
        writeJson(receiptPath,{chapterId:chapterPlan.chapterId,filmId:plan.filmId,filmRevision:plan.filmRevision,inputFingerprint:chapterPlan.inputFingerprint,status:"failed",reason:"injected-once"});
        const first=accepted.find(x=>x.chapterId==="chapter-one");
        if(first) writeJson(path.join(root,"first-pass.json"),{chapterOneSha256:first.outputSha256});
        const error=new Error("INJECTED_CHAPTER_FAILURE:"+chapterPlan.chapterId);error.code="INJECTED_CHAPTER_FAILURE";throw error;
      }
    }
    const workDir=path.join(root,"work",chapterPlan.chapterId);
    const rendered=createProject(story,execution,chapter,workDir);
    fs.mkdirSync(path.dirname(output),{recursive:true});
    fs.copyFileSync(rendered.output,output,fs.constants.COPYFILE_EXCL);
    const receipt={chapterId:chapterPlan.chapterId,sequence:chapterPlan.sequence,filmId:plan.filmId,filmRevision:plan.filmRevision,inputFingerprint:chapterPlan.inputFingerprint,outputPath:chapterPlan.outputPath,outputSha256:hashFile(output),durationSeconds:rendered.duration,qc:rendered.qc,status:"accepted",rendererVersion:RENDERER_VERSION};
    writeJson(receiptPath,receipt);
    accepted.push(receipt);
    process.stdout.write("RENDER_ACCEPTED "+chapterPlan.chapterId+" "+receipt.outputSha256+"\n");
  }
  if(accepted.length!==plan.chapters.length) fail("not all chapters accepted");
  const firstPass=readJson(path.join(root,"first-pass.json"),null);
  if(firstPass){
    const first=accepted.find(x=>x.chapterId==="chapter-one");
    if(!first||first.outputSha256!==firstPass.chapterOneSha256) fail("successful chapter output changed during retry");
  }
  const final=concatFinal(root,plan,accepted);
  const report={status:"synthetic-chapter-e2e-passed",filmId:plan.filmId,filmRevision:plan.filmRevision,chapters:accepted.map(x=>({chapterId:x.chapterId,sha256:x.outputSha256,status:x.status})),retryEvidence:{chapterOneReused:work.find(x=>x.chapterId==="chapter-one")?.action==="REUSE_ACCEPTED"||!!firstPass,chapterOneShaPreserved:!firstPass||accepted.find(x=>x.chapterId==="chapter-one").outputSha256===firstPass.chapterOneSha256,chapterTwoFailureInjected:fs.existsSync(path.join(root,"failure-injection/chapter-two.failed-once.json"))},final};
  writeJson(path.join(root,"e2e-report.json"),report);
  process.stdout.write(JSON.stringify(report,null,2)+"\n");
}
if(require.main===module){
  try{main(process.argv);}catch(error){
    process.stderr.write(error.message+"\n");
    if(error.code==="INJECTED_CHAPTER_FAILURE")process.exitCode=42;else process.exitCode=1;
  }
}
module.exports={safeInside,verifyProbe,makePlan};
