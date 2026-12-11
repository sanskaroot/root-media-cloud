"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright");
const animation = JSON.parse(fs.readFileSync(path.join(__dirname, "original-shape-pilot.json"), "utf8"));
const player = path.resolve("node_modules/lottie-web/build/player/lottie.min.js");
const out = path.resolve("evidence/lottie-batch4");
fs.mkdirSync(out, { recursive: true });
const html = `<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;width:1280px;height:720px;background:#302116}#stage{width:1280px;height:720px}</style></head><body><div id="stage"></div><script src="file://${player}"></script><script>
window.__renderReady = false;
const animation = ${JSON.stringify(animation)};
const instance = lottie.loadAnimation({container:document.getElementById("stage"),renderer:"svg",loop:false,autoplay:false,animationData:animation});
instance.addEventListener("DOMLoaded", () => { instance.goToAndStop(120, true); window.__renderReady = true; });
</script></body></html>`;
(async () => {
 const browser = await chromium.launch({headless:true,args:["--no-sandbox"]});
 try {
  const page = await browser.newPage({viewport:{width:1280,height:720},deviceScaleFactor:1});
  const htmlPath = path.join(out,"runtime-harness.html");\n  fs.writeFileSync(htmlPath,html);\n  await page.goto("file://"+htmlPath,{waitUntil:"load"});
  await page.waitForFunction(() => window.__renderReady === true, {timeout:15000});
  const info = await page.locator("#stage svg").evaluate(svg => ({width:svg.getAttribute("width"),height:svg.getAttribute("height"),nodes:svg.querySelectorAll("*").length}));
  if (!info.width || !info.height || info.nodes < 5) throw new Error("Lottie SVG renderer produced no meaningful vector DOM: "+JSON.stringify(info));
  await page.locator("#stage").screenshot({path:path.join(out,"lottie-runtime-frame-5s.png")});
  fs.writeFileSync(path.join(out,"runtime-render.json"),JSON.stringify({runtime:"lottie-web@5.13.0",renderer:"svg",browser:"Chromium (Playwright)",frame:120,timeSeconds:5,svg:info},null,2)+"\n");
  console.log("Lottie runtime SVG render: PASS "+JSON.stringify(info));
 } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exit(1); });
