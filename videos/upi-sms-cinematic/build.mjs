import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";

const out = path.resolve(".");
const audioSeconds = Number(process.env.AUDIO_SECONDS || 79);
if (!Number.isFinite(audioSeconds) || audioSeconds < 5 || audioSeconds > 900) throw new Error("Invalid AUDIO_SECONDS");
const shots = [
["HDFC, ICICI और Canara ग्राहक","तीनों बैंकों के ग्राहकों के लिए जरूरी अपडेट","bank","three-bank-intro"],
["ध्यान दीजिए!","जनवरी 2027 से SMS alert नियम बदलेंगे","phone","attention-phone"],
["छोटे पेमेंट पर SMS","हर छोटी रकम पर SMS नहीं आएगा","coin","small-payment"],
["SMS alert बंद होंगे","सिर्फ notification का तरीका बदलेगा","sms","notification-change"],
["सबसे पहले HDFC Bank","UPI transactions पर नया नियम","bank","hdfc-focus"],
["1 जनवरी 2027 से","HDFC की नई तारीख","calendar","hdfc-date"],
["₹500 या उससे कम के UPI","₹500 inclusive threshold","threshold","five-hundred"],
["SMS नहीं आएगा","यह बदलाव HDFC UPI SMS पर है","sms","silent-message"],
["अब ICICI Bank","यहाँ नियम सभी electronic transactions पर","bank","icici-focus"],
["7 जनवरी 2027 से","ICICI की effective date","calendar","icici-date"],
["₹500 या उससे कम","सभी electronic banking transactions","threshold","icici-threshold"],
["SMS alert बंद होंगे","₹500 से ऊपर SMS जारी रहेगा","sms","upper-limit"],
["और Canara Bank","Debit और credit की सीमा अलग","bank","canara-focus"],
["1 जनवरी 2027 से","Canara की effective date","calendar","canara-date"],
["₹200 तक debit पर SMS नहीं","SMS केवल ₹200 से ऊपर debit पर","debit","debit-two-hundred"],
["₹500 तक credit पर SMS नहीं","SMS केवल ₹500 से ऊपर credit पर","credit","credit-five-hundred"],
["ईमेल अलर्ट जारी रहेंगे","Email ID registered और updated रखें","email","email-alert"],
["अब जरा सोचिए…","छोटे पेमेंट की रोजमर्रा की स्थिति","person","daily-life"],
["चाय खरीदी ₹20 की","एक छोटा UPI payment","tea","tea-payment"],
["दोस्त को भेजे ₹300","एक और छोटा transfer","transfer","friend-transfer"],
["दुकान पर छोटा पेमेंट","QR scan और payment success","qr","shop-qr"],
["पैसे कट गए…","Account balance घटा","balance","balance-drop"],
["लेकिन SMS नहीं!","SMS bubble दिखाई नहीं देता","no-sms","missing-alert"],
["अगर धोखेबाज छोटी रकम निकाले","अनजान छोटे debits पर नज़र रखें","fraud","fraud-warning"],
["तो पता चलने में देर हो सकती है","Email और app alerts भी देखें","warning","late-detection"],
["₹499 की एक transaction","पहला छोटा debit","ledger","ledger-one"],
["फिर दूसरी…","दूसरा debit ledger में","ledger","ledger-two"],
["और फिर तीसरी!","तीसरा debit ledger में","ledger","ledger-three"],
["पैसा धीरे-धीरे गायब हो सकता है","छोटे debits को अनदेखा न करें","drain","small-drains"],
["इसलिए तीन काम जरूर कीजिए","अपना digital account सुरक्षित रखें","shield","three-actions"],
["पहला: Email ID अपडेट रखें","अपना सही email register करें","email","action-email"],
["दूसरा: Push Notifications ऑन रखें","बैंक ऐप की notifications चालू रखें","bell","action-notifications"],
["तीसरा: Transaction History चेक करें","नियमित रूप से statement देखें","history","action-history"],
["अनजान transaction दिखे तो बैंक को बताएं","तुरंत बैंक के official channel से संपर्क करें","support","report-bank"],
["Cyber हेल्पलाइन 1930 पर शिकायत करें","साइबर धोखाधड़ी की तुरंत रिपोर्ट करें","helpline","cyber-1930"],
["SMS नहीं आया, पैसा नहीं कटा—ऐसा नहीं","अपने account और app alerts भी जाँचें","clarify","important-clarification"],
["यह जानकारी परिवार और दोस्तों से शेयर करें","जागरूक रहें, सुरक्षित रहें","share","share-awareness"]
];

const esc = s => s.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");
const palettes = [["#FFD43B","#2EE59D","#FF5267"],["#65D7FF","#FFD43B","#A78BFA"],["#2EE59D","#FF9F43","#FF5267"]];
function art(i, title, kind, slug) {
  const [a,b,c] = palettes[i%palettes.length], n=i+1;
  const label = title.replaceAll("&","and");
  const common = `<defs><linearGradient id="g${n}" x1="0" y1="0" x2="1" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient><filter id="s${n}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="12"/></filter></defs>`;
  const base = `<circle cx="500" cy="500" r="${210+(i%5)*17}" fill="none" stroke="${a}" stroke-opacity=".18" stroke-width="5" stroke-dasharray="${18+i%7} 22" transform="rotate(${i*13} 500 500)"/><path d="M110 ${160+i*7%140} Q500 ${-40+i*11%170} 890 ${170+i*9%160}" fill="none" stroke="${b}" stroke-opacity=".22" stroke-width="5"/>`;
  let hero = "";
  if (["bank","phone","calendar","email","bell","history","support","helpline","share"].includes(kind)) {
    const shapes = {
      bank:`<path d="M170 360 500 180 830 360Z" fill="url(#g${n})"/><rect x="210" y="380" width="580" height="310" rx="34" fill="#15254C" stroke="${a}" stroke-width="14"/>${[280,420,560,700].map(x=>`<rect x="${x}" y="420" width="62" height="220" rx="15" fill="${b}" opacity=".9"/>`).join("")}<path d="M180 710H820" stroke="${a}" stroke-width="24" stroke-linecap="round"/>`,
      phone:`<rect x="330" y="120" width="340" height="760" rx="58" fill="#101A38" stroke="url(#g${n})" stroke-width="22"/><rect x="365" y="200" width="270" height="560" rx="20" fill="#20345E"/><circle cx="500" cy="820" r="24" fill="${a}"/><path d="M410 350h180M410 430h130M410 510h165" stroke="${b}" stroke-width="20" stroke-linecap="round"/>`,
      calendar:`<rect x="190" y="240" width="620" height="500" rx="40" fill="#15254C" stroke="${a}" stroke-width="16"/><path d="M190 370H810" stroke="${b}" stroke-width="22"/><path d="M340 190v110M660 190v110" stroke="${a}" stroke-width="30" stroke-linecap="round"/><text x="500" y="590" text-anchor="middle" font-size="150" font-weight="900" fill="#fff">${i%2? "07":"01"}</text>`,
      email:`<rect x="150" y="280" width="700" height="450" rx="40" fill="#17284F" stroke="${a}" stroke-width="16"/><path d="m170 320 330 260 330-260" fill="none" stroke="${b}" stroke-width="30" stroke-linejoin="round"/><circle cx="760" cy="260" r="92" fill="${c}"/><path d="m720 260 28 30 58-68" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round"/>`,
      bell:`<path d="M500 170c-150 0-210 110-210 260v130l-75 100h570l-75-100V430c0-150-60-260-210-260Z" fill="url(#g${n})"/><path d="M420 700c12 92 148 92 160 0" fill="none" stroke="${a}" stroke-width="28"/><circle cx="720" cy="260" r="65" fill="${c}"/>`,
      history:`<circle cx="500" cy="500" r="300" fill="#17284F" stroke="${a}" stroke-width="18"/><path d="M500 260v260l190 110" fill="none" stroke="${b}" stroke-width="38" stroke-linecap="round"/><path d="M240 300 180 220M760 300l60-80" stroke="${c}" stroke-width="24"/>`,
      support:`<path d="M200 510c0-190 130-330 300-330s300 140 300 330" fill="none" stroke="${a}" stroke-width="46"/><rect x="170" y="480" width="140" height="230" rx="45" fill="${b}"/><rect x="690" y="480" width="140" height="230" rx="45" fill="${b}"/><path d="M760 700q-30 130-180 130h-90" fill="none" stroke="${a}" stroke-width="26"/>`,
      helpline:`<circle cx="500" cy="500" r="300" fill="#15254C" stroke="${a}" stroke-width="18"/><text x="500" y="570" text-anchor="middle" font-size="180" font-weight="900" fill="#fff">1930</text><path d="M290 690h420" stroke="${b}" stroke-width="22" stroke-linecap="round"/>`,
      share:`<path d="M300 500 690 280M300 500l390 220" stroke="${a}" stroke-width="40" stroke-linecap="round"/><circle cx="260" cy="500" r="120" fill="${b}"/><circle cx="730" cy="250" r="120" fill="${c}"/><circle cx="730" cy="750" r="120" fill="${a}"/>`
    };
    hero=shapes[kind];
  } else if (["coin","threshold","debit","credit","balance","transfer","ledger","drain"].includes(kind)) {
    const amount = kind==="debit"?"₹200":kind==="credit"?"₹500":kind==="balance"?"₹":kind==="ledger"?"₹499":kind==="transfer"?"₹300":kind==="drain"?"−₹":"₹500";
    hero=`<circle cx="500" cy="500" r="280" fill="#17284F" stroke="${a}" stroke-width="28"/><circle cx="500" cy="500" r="225" fill="none" stroke="${b}" stroke-width="10" stroke-dasharray="22 18"/><text x="500" y="570" text-anchor="middle" font-size="142" font-weight="900" fill="#fff">${amount}</text><path d="M180 790q320 100 640 0" fill="none" stroke="${c}" stroke-width="20"/>${i%3===0?'<path d="M760 200l80-80m-80 80h-100m100-80v100" stroke="#fff" stroke-width="18"/>':''}`;
  } else if (kind==="sms"||kind==="no-sms"||kind==="clarify") {
    hero=`<path d="M170 260h660q55 0 55 55v330q0 55-55 55H420l-170 130v-130h-80q-55 0-55-55V315q0-55 55-55Z" fill="#17284F" stroke="${a}" stroke-width="18"/><path d="M290 390h420M290 490h300" stroke="${b}" stroke-width="30" stroke-linecap="round"/><circle cx="730" cy="700" r="120" fill="${c}"/><path d="m680 650 100 100m0-100L680 750" stroke="#fff" stroke-width="24" stroke-linecap="round"/>`;
  } else if (kind==="qr") {
    hero=`<rect x="200" y="200" width="600" height="600" rx="35" fill="#fff" stroke="${a}" stroke-width="20"/>${[0,1,2].map((v)=>`<rect x="${260+v*220}" y="${260+(v%2)*220}" width="150" height="150" fill="#142044"/><rect x="${290+v*220}" y="${290+(v%2)*220}" width="90" height="90" fill="${b}"/>`).join("")}<path d="M400 520h200v200H400z" fill="${c}"/>`;
  } else if (kind==="tea") {
    hero=`<path d="M280 360h390v300q0 120-120 120H400q-120 0-120-120Z" fill="#17284F" stroke="${a}" stroke-width="20"/><path d="M670 430h100q120 0 70 130-30 70-170 60" fill="none" stroke="${b}" stroke-width="30"/><path d="M390 300q-80-80 0-150m120 150q-80-80 0-150m120 150q-80-80 0-150" fill="none" stroke="${c}" stroke-width="18" stroke-linecap="round"/><text x="480" y="570" text-anchor="middle" font-size="82" font-weight="900" fill="#fff">₹20</text>`;
  } else if (kind==="person") {
    hero=`<circle cx="500" cy="300" r="115" fill="${a}"/><path d="M280 820q20-350 220-350t220 350Z" fill="#17284F" stroke="${b}" stroke-width="20"/><path d="M390 610 250 740m360-130 140 130" stroke="${c}" stroke-width="38" stroke-linecap="round"/><circle cx="760" cy="260" r="80" fill="${c}"/>`;
  } else if (kind==="fraud"||kind==="warning"||kind==="shield") {
    hero=`<path d="M500 150 790 260v230q0 240-290 360Q210 730 210 490V260Z" fill="#17284F" stroke="${a}" stroke-width="24"/><path d="M500 320v210" stroke="${c}" stroke-width="38" stroke-linecap="round"/><circle cx="500" cy="630" r="25" fill="${c}"/><path d="m380 510 80 80 160-180" fill="none" stroke="${b}" stroke-width="24" stroke-linecap="round"/>`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 1000" role="img" aria-label="${esc(label)}"><title>${esc(label)}</title>${common}<circle cx="500" cy="500" r="440" fill="#0B1534"/>${base}<g transform="rotate(${(i%7-3)*2} 500 500)">${hero}</g><path d="M120 850H880" stroke="${a}" stroke-opacity=".5" stroke-width="8"/><text x="500" y="925" text-anchor="middle" font-family="sans-serif" font-size="28" letter-spacing="5" fill="#DCE8FF">SANSKAROOT • UPI ALERT • ${String(n).padStart(2,"0")}</text></svg>`;
}

fs.mkdirSync(path.join(out,"assets"),{recursive:true});

const per = audioSeconds / shots.length;
const compositionDir = path.join(out, "compositions");
const assetDir = path.join(out, "assets");
const fontDir = path.join(assetDir, "fonts");
fs.mkdirSync(assetDir, { recursive: true });
fs.mkdirSync(compositionDir, { recursive: true });
fs.mkdirSync(fontDir, { recursive: true });

const installedFontDir = path.join(out, "node_modules", "@fontsource", "noto-sans-devanagari", "files");
if (!fs.existsSync(installedFontDir)) throw new Error("Pinned Noto Sans Devanagari package files are missing");
const fontFiles = fs.readdirSync(installedFontDir).filter(x => x.endsWith(".woff2") && x.includes("devanagari"));
fontFiles.sort((a,b) => (b.includes("wght") ? 2 : b.includes("700-normal") ? 1 : 0) - (a.includes("wght") ? 2 : a.includes("700-normal") ? 1 : 0));
if (!fontFiles.length) throw new Error("No Devanagari WOFF2 found in pinned Fontsource package");
const fontSource = fontFiles[0];
fs.copyFileSync(path.join(installedFontDir, fontSource), path.join(fontDir, "noto-sans-devanagari.woff2"));
const fontWeight = fontSource.includes("wght") ? "100 900" : "700";
const fontLicense = path.join(out, "node_modules", "@fontsource", "noto-sans-devanagari", "LICENSE");
if (fs.existsSync(fontLicense)) fs.copyFileSync(fontLicense, path.join(fontDir, "OFL-1.1.txt"));

const sceneRecords = shots.map((s, i) => {
  const n = String(i + 1).padStart(2, "0");
  const id = "shot-" + n;
  const asset = "shot-" + n + "-" + s[3] + ".svg";
  const start = i * per;
  const slot = i === shots.length - 1 ? audioSeconds - start : per;
  fs.writeFileSync(path.join(assetDir, asset), art(i, s[0], s[2], s[3]));
  const child = [
    '<template id="' + id + '-template">',
    '<div data-composition-id="' + id + '" data-width="1080" data-height="1920" class="shot-root">',
    '<style>',
    '[data-composition-id="' + id + '"]{position:relative;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse at 50% 40%,' + (i % 2 ? "#183c49" : "#243b69") + ',#080e22 72%);color:#fff;font-family:"Noto Sans Devanagari",sans-serif}',
    '[data-composition-id="' + id + '"] .grid{position:absolute;inset:0;background-image:linear-gradient(#fff 1px,transparent 1px),linear-gradient(90deg,#fff 1px,transparent 1px);background-size:100px 100px;opacity:.035}',
    '[data-composition-id="' + id + '"] .eyebrow{position:absolute;top:120px;left:76px;color:#2EE59D;font:800 24px monospace;letter-spacing:4px}',
    '[data-composition-id="' + id + '"] .headline{position:absolute;top:270px;left:70px;right:70px;min-height:260px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:82px;line-height:1.22;font-weight:900;text-shadow:0 10px 35px #000a;margin:0}',
    '[data-composition-id="' + id + '"] .art{position:absolute;left:195px;top:680px;width:690px;height:690px;object-fit:contain;filter:drop-shadow(0 35px 55px #0009)}',
    '[data-composition-id="' + id + '"] .orbit{position:absolute;left:180px;top:665px;width:720px;height:720px;border:2px solid #FFD43B66;border-radius:50%;box-sizing:border-box}',
    '[data-composition-id="' + id + '"] .orbit:before{content:"";position:absolute;inset:38px;border:2px dashed #2EE59D77;border-radius:50%}',
    '[data-composition-id="' + id + '"] .support{position:absolute;left:78px;right:78px;bottom:270px;min-height:150px;padding:32px 38px;border:2px solid #ffffff30;border-radius:30px;background:#101d3bea;color:#f1f5ff;font-size:39px;line-height:1.4;font-weight:700;text-align:center;box-shadow:0 24px 60px #0006}',
    '[data-composition-id="' + id + '"] .shotno{position:absolute;left:80px;right:80px;bottom:110px;color:#9fb1d9;font:700 23px monospace;letter-spacing:5px;text-align:center}',
    '</style>',
    '<div class="grid"></div><div class="eyebrow">UPI ALERT UPDATE · ' + n + ' / 37</div>',
    '<h1 class="headline" id="' + id + '-title">' + esc(s[0]) + '</h1>',
    '<div class="orbit" id="' + id + '-orbit"></div>',
    '<img class="art" id="' + id + '-art" src="../assets/' + asset + '" alt="' + esc(s[3]) + '"/>',
    '<p class="support" id="' + id + '-support">' + esc(s[1]) + '</p>',
    '<div class="shotno">' + n + ' / 37</div>',
    '<script>',
    'const tl = gsap.timeline({ paused: true });',
    'tl.fromTo("#' + id + '-title",{opacity:0,y:54,scale:.94},{opacity:1,y:0,scale:1,duration:.72,ease:"power3.out"},.08);',
    'tl.fromTo("#' + id + '-art",{opacity:0,scale:.78,rotation:' + (i % 2 ? 7 : -7) + '},{opacity:1,scale:1,rotation:0,duration:.95,ease:"back.out(1.35)"},.18);',
    'tl.fromTo("#' + id + '-support",{opacity:0,y:42},{opacity:1,y:0,duration:.62,ease:"power2.out"},.48);',
    'tl.to("#' + id + '-orbit",{rotation:' + (i % 2 ? -18 : 18) + ',scale:1.04,duration:' + slot.toFixed(9) + ',ease:"none"},0);',
    'tl.to({}, {duration:' + slot.toFixed(9) + '}, 0);',
    'window.__timelines["' + id + '"] = tl;',
    '</script>',
    '</div></template>'
  ].join("\n");
  fs.writeFileSync(path.join(compositionDir, id + ".html"), child);
  return { id, start: Number(start.toFixed(9)), duration: Number(slot.toFixed(9)), headline: s[0], support: s[1], asset: "assets/" + asset, composition: "compositions/" + id + ".html", motion: "paused GSAP scene timeline + unique SVG artwork" };
});

const rootClips = sceneRecords.map(r =>
  '<div class="clip scene-host" id="host-' + r.id + '" data-composition-id="' + r.id + '" data-composition-src="' + r.composition + '" data-start="' + r.start + '" data-duration="' + r.duration + '" data-track-index="0" data-width="1080" data-height="1920"></div>'
).join("\n");
const html = [
'<!doctype html><html lang="hi"><head><meta charset="utf-8"><meta name="viewport" content="width=1080,initial-scale=1"><title>UPI SMS Alert — Sanskaroot</title>',
'<style>@font-face{font-family:"Noto Sans Devanagari";src:url("assets/fonts/noto-sans-devanagari.woff2") format("woff2");font-style:normal;font-weight:' + fontWeight + ';font-display:block}*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#070D20}#root{position:relative;width:1080px;height:1920px;overflow:hidden;background:#070D20}#three-bg{position:absolute;inset:0;width:1080px;height:1920px;z-index:0;pointer-events:none}.scene-host{position:absolute;inset:0;width:1080px;height:1920px;z-index:1}</style>',
'<script src="node_modules/gsap/dist/gsap.min.js"></script></head><body>',
'<div id="root" data-composition-id="upi-sms-alert" data-start="0" data-width="1080" data-height="1920" data-duration="' + audioSeconds + '">',
'<canvas id="three-bg" width="1080" height="1920"></canvas>',
rootClips,
'<audio id="narration" data-start="0" data-duration="' + audioSeconds + '" data-track-index="10" data-volume="1" src="upisms.m4a"></audio>',
'</div>',
'<script>const rootTimeline=gsap.timeline({paused:true});rootTimeline.to({}, {duration:' + audioSeconds + '}, 0);window.__timelines["upi-sms-alert"]=rootTimeline;</script>',
'<script type="module">',
'import * as THREE from "./node_modules/three/build/three.module.js";',
'const canvas=document.querySelector("#three-bg");const renderer=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true});renderer.setPixelRatio(1);renderer.setSize(1080,1920,false);',
'const scene=new THREE.Scene();const camera=new THREE.PerspectiveCamera(42,1080/1920,.1,100);camera.position.set(0,0,17);',
'const group=new THREE.Group();scene.add(group);',
'for(let i=0;i<95;i++){const geo=new THREE.IcosahedronGeometry(.025+(i%4)*.012,0);const mat=new THREE.MeshBasicMaterial({color:[0x2ee59d,0xffd43b,0x65d7ff][i%3],transparent:true,opacity:.22});const p=new THREE.Mesh(geo,mat);p.position.set(Math.sin(i*12.989)*7,Math.cos(i*4.141)*11,-(i%20)*.22);group.add(p)}',
'const ring=new THREE.Mesh(new THREE.TorusGeometry(5.4,.012,6,160),new THREE.MeshBasicMaterial({color:0x2ee59d,transparent:true,opacity:.18}));ring.rotation.x=.4;group.add(ring);',
'const draw=()=>renderer.render(scene,camera);const master=window.__timelines["upi-sms-alert"];master.to(group.rotation,{z:.22,duration:' + audioSeconds + ',ease:"none",onUpdate:draw},0);master.to(ring.rotation,{z:Math.PI*2,duration:' + audioSeconds + ',ease:"none",onUpdate:draw},0);master.eventCallback("onUpdate",draw);draw();',
'</script></body></html>'
].join("\n");
fs.writeFileSync(path.join(out, "index.html"), html);
const storyboard = { title:"UPI SMS Alert — voice-led cinematic explainer", resolution:"1080x1920", fps:30, durationSeconds:audioSeconds, shotCount:37, voice:"upisms.m4a", timing:"equal provisional split; not speech-aligned; final creative approval requires narration alignment review", shots:sceneRecords };
fs.writeFileSync(path.join(out, "storyboard.json"), JSON.stringify(storyboard, null, 2));

const svgFiles = fs.readdirSync(assetDir).filter(x => /^shot-.*\.svg$/.test(x));
const svgHashes = svgFiles.map(x => crypto.createHash("sha256").update(fs.readFileSync(path.join(assetDir,x))).digest("hex"));
const childFiles = fs.readdirSync(compositionDir).filter(x => /^shot-\d\d\.html$/.test(x));
const ids = sceneRecords.map(x => x.id);
if (svgFiles.length !== 37 || new Set(svgHashes).size !== 37) throw new Error("Expected exactly 37 unique SVG assets");
if (childFiles.length !== 37 || new Set(ids).size !== 37) throw new Error("Expected exactly 37 unique shot sub-compositions");
if (Math.abs(sceneRecords.reduce((a,x)=>a+x.duration,0)-audioSeconds) > 0.0000001) throw new Error("Shot host durations do not sum to narration duration");
if (!html.includes('<audio id="narration"') || !html.includes('window.__timelines["upi-sms-alert"]')) throw new Error("Root narration/timeline contract missing");
for (const r of sceneRecords) {
  const child = fs.readFileSync(path.join(out,r.composition),"utf8");
  if (!child.includes('window.__timelines["'+r.id+'"]') || !child.includes('data-composition-id="'+r.id+'"')) throw new Error("Missing child timeline registration: "+r.id);
}
console.log("BUILD PASS: 37 unique SVGs, 37 nested compositions, finite registered timelines, local font, root audio, portrait 1080x1920, "+audioSeconds+"s");
