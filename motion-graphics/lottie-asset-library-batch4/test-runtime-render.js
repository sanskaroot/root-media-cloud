"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright");
const animation = JSON.parse(fs.readFileSync(path.join(__dirname, "original-shape-pilot.json"), "utf8"));
const player = path.resolve("node_modules/lottie-web/build/player/lottie.min.js");
const out = path.resolve("evidence/lottie-batch4");
fs.mkdirSync(out, { recursive: true });
const html = `<!doctype html>
<html><head><meta charset="utf-8">
<style>html,body{margin:0;width:1280px;height:720px;background:#302116}#stage{width:1280px;height:720px}</style>
</head><body><div id="stage"></div>
<script src="file://${player}"></script>
<script>
window.__renderReady = false;
window.__renderError = null;
const animationData = ${JSON.stringify(animation)};
if (!window.lottie) {
  window.__renderError = "lottie-web global failed to load";
} else {
  const instance = window.lottie.loadAnimation({
    container: document.getElementById("stage"),
    renderer: "svg",
    loop: false,
    autoplay: false,
    animationData
  });
  instance.addEventListener("DOMLoaded", () => {
    instance.goToAndStop(120, true);
    window.__renderReady = true;
  });
  instance.addEventListener("data_failed", () => {
    window.__renderError = "Lottie animation data failed";
  });
}
</script></body></html>`;
(async () => {
  const browser = await chromium.launch({ headless: true, args: ["--no-sandbox"] });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
    const pageErrors = [];
    page.on("pageerror", error => pageErrors.push(error.message));
    page.on("console", message => {
      if (message.type() === "error") pageErrors.push(message.text());
    });
    const htmlPath = path.join(out, "runtime-harness.html");
    fs.writeFileSync(htmlPath, html);
    await page.goto("file://" + htmlPath, { waitUntil: "load" });
    await page.waitForFunction(() => window.__renderReady === true || window.__renderError !== null, { timeout: 15000 });
    const state = await page.evaluate(() => ({ ready: window.__renderReady, error: window.__renderError, hasLottie: Boolean(window.lottie) }));
    if (!state.ready) throw new Error("Lottie runtime did not become ready: " + JSON.stringify({ state, pageErrors }));
    const info = await page.locator("#stage svg").evaluate(svg => {
      const rect = element => {
        const r = element.getBoundingClientRect();
        return { x: r.x, y: r.y, width: r.width, height: r.height };
      };
      return {
        width: svg.getAttribute("width"),
        height: svg.getAttribute("height"),
        viewBox: svg.getAttribute("viewBox"),
        preserveAspectRatio: svg.getAttribute("preserveAspectRatio"),
        rootBounds: rect(svg),
        nodes: svg.querySelectorAll("*").length,
        groups: [...svg.querySelectorAll("g")].map((g, index) => ({
          index, name: g.getAttribute("data-name"),
          transform: g.getAttribute("transform"), bounds: rect(g)
        })),
        shapes: [...svg.querySelectorAll("path, ellipse, rect")].map((el, index) => ({
          index, tag: el.tagName, name: el.getAttribute("data-name"),
          fill: getComputedStyle(el).fill,
          transform: el.getAttribute("transform"), bounds: rect(el),
          svgBBox: (() => { try { const b = el.getBBox(); return { x: b.x, y: b.y, width: b.width, height: b.height }; } catch (error) { return { error: error.message }; } })()
        })),
        outerHTML: svg.outerHTML
      };
    });
    await page.locator("#stage").screenshot({ path: path.join(out, "lottie-runtime-frame-5s.png") });
    fs.writeFileSync(path.join(out, "runtime-svg-diagnostic.json"), JSON.stringify(info, null, 2) + "\\n");
    const compactInfo = { ...info };
    delete compactInfo.outerHTML;
    fs.writeFileSync(path.join(out, "runtime-render.json"), JSON.stringify({
      runtime: "lottie-web@5.13.0", renderer: "svg", browser: "Chromium (Playwright)",
      frame: 120, timeSeconds: 5, svg: compactInfo, pageErrors
    }, null, 2) + "\\n");
    const expectedCenters = [
      { fill: "rgb(255, 198, 89)", name: "golden-circle", x: 940, y: 300 },
      { fill: "rgb(249, 232, 196)", name: "cream-card", x: 640, y: 480 }
    ];
    for (const expected of expectedCenters) {
      const shape = info.shapes.find(item => item.fill === expected.fill);
      if (!shape) throw new Error("Missing rendered shape " + expected.name + ": " + JSON.stringify(info.shapes));
      const centerX = shape.bounds.x + shape.bounds.width / 2;
      const centerY = shape.bounds.y + shape.bounds.height / 2;
      if (Math.abs(centerX - expected.x) > 2 || Math.abs(centerY - expected.y) > 2) {
        throw new Error("Rendered geometry mismatch for " + expected.name + ": expected center [" + expected.x + "," + expected.y + "], got [" + centerX + "," + centerY + "]");
      }
    }
    if (!info.width || !info.height || info.nodes < 5) throw new Error("Lottie SVG renderer produced no meaningful vector DOM: " + JSON.stringify(info));
    await page.locator("#stage").screenshot({ path: path.join(out, "lottie-runtime-frame-5s.png") });
    fs.writeFileSync(path.join(out, "runtime-svg-diagnostic.json"), JSON.stringify(info, null, 2) + "\n");
    delete info.outerHTML;
    fs.writeFileSync(path.join(out, "runtime-render.json"), JSON.stringify({
      runtime: "lottie-web@5.13.0",
      renderer: "svg",
      browser: "Chromium (Playwright)",
      frame: 120,
      timeSeconds: 5,
      svg: info,
      pageErrors
    }, null, 2) + "\n");
    console.log("Lottie runtime SVG render: PASS " + JSON.stringify(info));
  } finally {
    await browser.close();
  }
})().catch(error => {
  console.error(error);
  process.exit(1);
});
