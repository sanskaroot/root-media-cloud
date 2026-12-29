(function () {
  "use strict";

  // Synchronous load so GSAP timeline is ready at frame 0 for HyperFrames
  var xhr = new XMLHttpRequest();
  xhr.open("GET", "reel_data.json", false);
  xhr.send(null);
  var DATA = JSON.parse(xhr.responseText);

  var TOTAL = DATA.total_duration;
  var SEGMENTS = DATA.segments;
  var WORDS = DATA.words;

  var canvas = document.getElementById("bg-bubbles");
  var ctx = canvas.getContext("2d");
  var actBadge = document.getElementById("act-badge");
  var progressFill = document.getElementById("progress-fill");
  var mainCard = document.getElementById("main-card");
  var cardKicker = document.getElementById("card-kicker");
  var cardTitle = document.getElementById("card-title");
  var cardSub = document.getElementById("card-sub");
  var visualStage = document.getElementById("visual-stage");
  var cardPills = document.getElementById("card-pills");
  var captionZone = document.getElementById("caption-zone");

  // Deterministic seeded frosted-glass bubbles
  var bubbles = [];
  for (var i = 0; i < 20; i++) {
    var seed = (i * 9301 + 49297) % 233280;
    var r1 = seed / 233280;
    var r2 = ((seed * 7 + 13) % 233280) / 233280;
    bubbles.push({
      x: 60 + r1 * 960,
      y: 100 + r2 * 1720,
      rad: 62 + (i % 5) * 32,
      speedY: 68 + (i % 4) * 24,
      phase: i * 0.75,
      blueTint: i % 2 === 0,
    });
  }

  function drawBubbles(t) {
    ctx.clearRect(0, 0, 1080, 1920);
    // Moving frost light-sweep band across canvas
    var sweepY = ((t * 160) % 2400) - 300;
    var sweepGrad = ctx.createLinearGradient(0, sweepY - 260, 1080, sweepY + 260);
    sweepGrad.addColorStop(0, "rgba(255, 255, 255, 0)");
    sweepGrad.addColorStop(0.5, "rgba(255, 255, 255, 0.42)");
    sweepGrad.addColorStop(1, "rgba(255, 255, 255, 0)");
    ctx.fillStyle = sweepGrad;
    ctx.fillRect(0, 0, 1080, 1920);

    // Subtle blueprint dot grid
    ctx.fillStyle = "rgba(37, 99, 235, 0.11)";
    var offsetY = (t * 42) % 72;
    for (var gx = 36; gx < 1080; gx += 72) {
      for (var gy = offsetY; gy < 1920; gy += 72) {
        ctx.beginPath();
        ctx.arc(gx, gy, 2.6, 0, Math.PI * 2);
        ctx.fill();
      }
    }

    for (var j = 0; j < bubbles.length; j++) {
      var b = bubbles[j];
      var y = (b.y - t * b.speedY) % 2200;
      if (y < -180) y += 2200;
      var x = b.x + Math.sin(t * 1.15 + b.phase) * 52;
      var grad = ctx.createRadialGradient(
        x - b.rad * 0.3,
        y - b.rad * 0.3,
        b.rad * 0.1,
        x,
        y,
        b.rad
      );
      if (b.blueTint) {
        grad.addColorStop(0, "rgba(255, 255, 255, 0.82)");
        grad.addColorStop(0.65, "rgba(147, 197, 253, 0.28)");
        grad.addColorStop(1, "rgba(37, 99, 235, 0.04)");
      } else {
        grad.addColorStop(0, "rgba(255, 255, 255, 0.88)");
        grad.addColorStop(0.7, "rgba(255, 255, 255, 0.32)");
        grad.addColorStop(1, "rgba(255, 255, 255, 0.03)");
      }
      ctx.fillStyle = grad;
      ctx.beginPath();
      ctx.arc(x, y, b.rad, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  // Group words into clean 5-word caption pages
  var pages = [];
  for (var w = 0; w < WORDS.length; w += 5) {
    var slice = WORDS.slice(w, w + 5);
    pages.push({
      start: slice[0].start,
      end: slice[slice.length - 1].end + 0.15,
      words: slice,
    });
  }

  var lastSegId = "";
  var lastPageIdx = -1;

  function setPills(items, activeIdx) {
    cardPills.innerHTML = items
      .map(function (label, idx) {
        return '<span class="tag-pill' + (idx === activeIdx ? " active" : "") + '">' + label + "</span>";
      })
      .join("");
  }

  function renderVisual(seg, localT) {
    var p = Math.max(0, Math.min(1, localT / Math.max(0.5, seg.duration)));
    var v = seg.visual;

    if (v === "hook_strikethrough") {
      cardKicker.textContent = "ACT 01 • THE SHIFT";
      cardTitle.innerHTML =
        '<span class="strike-wrap">सिर्फ़ चैटबॉट<svg class="strike-svg" viewBox="0 0 300 18"><line x1="0" y1="9" x2="' +
        Math.round(Math.min(1, p * 2.2) * 300) +
        '" y2="9" stroke="#EF4444" stroke-width="8" stroke-linecap="round"/></svg></span><br/><span style="color:#2563EB">अब खुद चिप डिज़ाइन!</span>';
      cardSub.textContent = "AI अपना नया दिमाग खुद बना रहा है";
      visualStage.innerHTML =
        '<svg width="360" height="360" viewBox="0 0 360 360">' +
        '<rect x="60" y="60" width="240" height="240" rx="44" fill="#EFF6FF" stroke="#2563EB" stroke-width="6"/>' +
        '<rect x="115" y="115" width="130" height="130" rx="22" fill="#2563EB" transform="rotate(' +
        (p * 18).toFixed(1) +
        ' 180 180)"/>' +
        '<text x="180" y="192" text-anchor="middle" fill="#fff" font-size="38" font-weight="800" font-family="Poppins">AI²</text>' +
        "</svg>";
      setPills(["AUTONOMOUS", "HARDWARE", "2026"], 0);
    } else if (v === "typing_card") {
      cardKicker.textContent = "REAL TECH LEAP";
      var full = "GPT-Ada";
      var chars = Math.max(1, Math.round(Math.min(1, p * 1.8) * full.length));
      cardTitle.textContent = full.slice(0, chars) + (p < 0.75 ? "|" : "");
      cardSub.textContent = "Not Sci-Fi. Real Engineering.";
      visualStage.innerHTML =
        '<div class="mac-frame"><div class="mac-blue">$ init_voyager --mode=chip-architect</div>' +
        '<div>&gt; Target: <span class="mac-ok">Autonomous Silicon</span></div>' +
        '<div>&gt; Status: <span class="mac-ok">' +
        (p > 0.45 ? "ACTIVE ✔" : "INITIALIZING...") +
        "</span></div></div>";
      setPills(["OPENAI", "VOYAGER", "SILICON"], 1);
    } else if (v === "voyager_flip") {
      cardKicker.textContent = "ACT 02 • LIMITED ACCESS";
      cardTitle.textContent = "OpenAI Voyager";
      cardSub.textContent = "GPT-Ada Engineering Core";
      var drawLen = Math.round(Math.min(1, p * 1.5) * 420);
      visualStage.innerHTML =
        '<svg width="500" height="320" viewBox="0 0 500 320">' +
        '<path d="M90 160 L250 70 L410 160 L250 250 Z" fill="none" stroke="#2563EB" stroke-width="5" stroke-dasharray="420" stroke-dashoffset="' +
        (420 - drawLen) +
        '"/>' +
        '<circle cx="90" cy="160" r="24" fill="#2563EB"/><circle cx="250" cy="70" r="24" fill="#10B981"/>' +
        '<circle cx="410" cy="160" r="24" fill="#F59E0B"/><circle cx="250" cy="250" r="24" fill="#0F172A"/>' +
        '<circle cx="250" cy="160" r="34" fill="#2563EB"/><text x="250" y="168" text-anchor="middle" fill="#fff" font-size="20" font-weight="800">ADA</text>' +
        "</svg>";
      setPills(["CHIPS", "KERNELS", "SYSTEMS"], 0);
    } else if (v === "abc_stepper") {
      cardKicker.textContent = "3 CORE CAPABILITIES";
      cardTitle.textContent = "सिर्फ़ चैट नहीं — असली इंजीनियरिंग";
      cardSub.textContent = "A: Chip Design  •  B: GPU Code  •  C: Architecture";
      var activeStep = p < 0.33 ? 0 : p < 0.66 ? 1 : 2;
      var labels = ["A • Chip Design", "B • Kernel Code", "C • Hardware"];
      var html = '<div style="display:flex;gap:18px;align-items:center;">';
      for (var k = 0; k < 3; k++) {
        var on = k <= activeStep;
        html +=
          '<div style="padding:28px 22px;border-radius:26px;width:220px;background:' +
          (on ? "#2563EB" : "#F1F5F9") +
          ";color:" +
          (on ? "#fff" : "#475569") +
          ';font-weight:800;font-size:24px;box-shadow:0 12px 24px rgba(15,23,42,0.08);">' +
          labels[k] +
          "</div>";
      }
      html += "</div>";
      visualStage.innerHTML = html;
      setPills(["CHIP RTL", "CUDA/TRITON", "SOLVER"], activeStep);
    } else if (v === "split_flap_cost") {
      cardKicker.textContent = "ACT 03 • BENCHMARK COST";
      cardTitle.textContent = "हार्डवेयर खर्च में भारी गिरावट";
      cardSub.textContent = "OpenAI Benchmark Scenario";
      var costVal = Math.round(100 - Math.min(1, p * 1.45) * 72);
      var pad = costVal < 100 ? (costVal < 10 ? "00" + costVal : "0" + costVal) : "" + costVal;
      visualStage.innerHTML =
        '<div style="display:flex;flex-direction:column;align-items:center;gap:22px;">' +
        '<div class="split-flap"><span>$' +
        pad +
        'M</span></div>' +
        '<div class="savings-badge">' +
        (p > 0.55 ? "-72% ($72M SAVED)" : "OPTIMIZING...") +
        "</div></div>";
      setPills(["BENCHMARK", "$100M → $28M", "NO NEW HARDWARE"], 1);
    } else if (v === "code_vs_gpu") {
      cardKicker.textContent = "HOW WAS $72M SAVED?";
      cardTitle.textContent = "नया GPU नहीं — बेहतर कोड!";
      cardSub.textContent = "Pure Software & Kernel Optimization";
      visualStage.innerHTML =
        '<div style="display:flex;gap:26px;width:100%;justify-content:center;">' +
        '<div style="width:320px;padding:34px;border-radius:30px;background:#FEF2F2;border:2px solid #FECACA;">' +
        '<div style="font-size:48px;">❌</div><div style="font-size:28px;font-weight:800;color:#B91C1C;margin-top:10px;">Buy More GPUs</div><div style="font-size:22px;color:#7F1D1D;">$100M Cost</div></div>' +
        '<div style="width:320px;padding:34px;border-radius:30px;background:#ECFDF5;border:3px solid #10B981;transform:scale(' +
        (1 + Math.min(1, p * 1.5) * 0.06).toFixed(3) +
        ');"> <div style="font-size:48px;">✔</div><div style="font-size:28px;font-weight:800;color:#047857;margin-top:10px;">Optimize Code</div><div style="font-size:22px;color:#065F46;">$28M Cost</div></div></div>';
      setPills(["ZERO NEW CHIPS", "SMART CODE", "-72%"], 2);
    } else if (v === "chefs_grid_idle") {
      cardKicker.textContent = "ACT 04 • THE KITCHEN ANALOGY";
      cardTitle.textContent = "100 रसोइये • 50% खाली!";
      cardSub.textContent = "Waiting for Ingredients = Idle GPU Cores";
      var gHtml = '<div class="orb-grid">';
      for (var c = 0; c < 100; c++) {
        var lit = c < 50;
        gHtml += '<div class="orb' + (lit ? " lit" : "") + '"></div>';
      }
      gHtml += "</div>";
      visualStage.innerHTML = gHtml;
      setPills(["50% IDLE", "MEMORY BOTTLENECK", "WASTED"], 0);
    } else if (v === "chefs_grid_active") {
      cardKicker.textContent = "MULTI-AGENT GPU SYNC";
      cardTitle.textContent = "100% कोर फुल स्पीड!";
      cardSub.textContent = "GPT-Ada Rewrote GPU Kernels";
      var activeCount = Math.min(100, 50 + Math.round(p * 65));
      var gHtml2 = '<div class="orb-grid">';
      for (var c2 = 0; c2 < 100; c2++) {
        var cls = c2 < activeCount ? (c2 % 5 === 0 ? " gold" : " lit") : "";
        gHtml2 += '<div class="orb' + cls + '"></div>';
      }
      gHtml2 += "</div>";
      visualStage.innerHTML = gHtml2;
      setPills(["100% SYNC", "PARALLEL AGENTS", "ZERO WASTE"], 1);
    } else if (v === "riscv_3d_explode") {
      cardKicker.textContent = "ACT 05 • AI CHIP ARCHITECT";
      cardTitle.textContent = "64-Bit RISC-V Processor";
      cardSub.textContent = "AI Wrote Circuit Layout & RTL";
      var spread = Math.round(Math.min(1, p * 1.4) * 58);
      visualStage.innerHTML =
        '<div class="chip-stack">' +
        '<div class="chip-layer" style="background:linear-gradient(135deg,#1E3A8A,#2563EB);transform:translateZ(' +
        -spread +
        'px);">L1/L2 CACHE</div>' +
        '<div class="chip-layer" style="background:linear-gradient(135deg,#047857,#10B981);transform:translateZ(0px);">64-BIT ALU PIPELINE</div>' +
        '<div class="chip-layer" style="background:linear-gradient(135deg,#D97706,#F59E0B);transform:translateZ(' +
        spread +
        'px);">RISC-V DECODER</div></div>';
      setPills(["64-BIT", "RISC-V", "AUTONOMOUS RTL"], 2);
    } else if (v === "macbook_linux_boot") {
      cardKicker.textContent = "SIMULATION MILESTONE";
      cardTitle.textContent = "Linux Booted ✔ • 5× Speed";
      cardSub.textContent = "Avg ~5× Throughput vs Baseline";
      visualStage.innerHTML =
        '<div class="mac-frame">' +
        '<div class="mac-blue">[0.00s] RISC-V 64-bit Core Ready</div>' +
        '<div>[0.42s] Mounting rootfs... <span class="mac-ok">[ OK ]</span></div>' +
        '<div>[1.10s] Linux Kernel Booted <span class="mac-ok">[ OK ]</span></div>' +
        '<div style="margin-top:16px;font-size:32px;color:#FBBF24;font-weight:800;">THROUGHPUT: ' +
        (1 + Math.min(1, p * 1.5) * 4).toFixed(1) +
        "× FASTER</div></div>";
      setPills(["LINUX BOOT ✔", "~5× THROUGHPUT", "SIMULATION"], 1);
    } else if (v === "sim_badge_pill") {
      cardKicker.textContent = "HONEST FACT CHECK";
      cardTitle.textContent = "सिमुलेशन ≠ असली भौतिक चिप";
      cardSub.textContent = "Verified in Software Simulation Only";
      visualStage.innerHTML =
        '<div style="padding:38px 44px;border-radius:34px;background:#FFFBEB;border:3px solid #F59E0B;max-width:680px;">' +
        '<div style="font-size:52px;">🧪</div>' +
        '<div style="font-size:32px;font-weight:800;color:#92400E;margin-top:10px;">100% Transparency</div>' +
        '<div style="font-size:26px;color:#78350F;margin-top:8px;">Results are from CPU simulation benchmarks — physical silicon fab test is still next.</div></div>';
      setPills(["NO HYPE", "VERIFIED FACTS", "SIMULATION"], 0);
    } else if (v === "recursive_orbit") {
      cardKicker.textContent = "ACT 06 • THE RECURSIVE LOOP";
      cardTitle.textContent = "इंसान → कंप्यूटर → AI → नया चिप";
      cardSub.textContent = "Intelligence Accelerating Intelligence";
      var ang = (p * 360).toFixed(1);
      visualStage.innerHTML =
        '<svg width="400" height="360" viewBox="0 0 400 360">' +
        '<circle cx="200" cy="180" r="120" fill="none" stroke="#93C5FD" stroke-width="6" stroke-dasharray="14 10"/>' +
        '<g transform="rotate(' +
        ang +
        ' 200 180)">' +
        '<circle cx="200" cy="60" r="34" fill="#0F172A"/><text x="200" y="67" text-anchor="middle" fill="#fff" font-size="16" font-weight="700">HUMAN</text>' +
        '<circle cx="320" cy="180" r="34" fill="#2563EB"/><text x="320" y="187" text-anchor="middle" fill="#fff" font-size="16" font-weight="700">CHIP</text>' +
        '<circle cx="200" cy="300" r="34" fill="#10B981"/><text x="200" y="307" text-anchor="middle" fill="#fff" font-size="16" font-weight="700">AI</text>' +
        '<circle cx="80" cy="180" r="34" fill="#F59E0B"/><text x="80" y="187" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">NEXT</text>' +
        "</g></svg>";
      setPills(["RECURSIVE", "CO-EVOLUTION", "2026+"], 1);
    } else if (v === "isometric_orb_zoom") {
      cardKicker.textContent = "ACT 07 • EXPONENTIAL FUTURE";
      cardTitle.textContent = "बुद्धिमत्ता बना रही है नई बुद्धिमत्ता";
      cardSub.textContent = "The Speed of Tech Will Never Be the Same";
      var gHtml3 = '<div class="orb-grid" style="transform:perspective(700px) rotateX(24deg) scale(' + (0.95 + p * 0.14).toFixed(3) + ');">';
      for (var c3 = 0; c3 < 40; c3++) {
        var isHero = c3 === 14 || c3 === 15 || c3 === 24 || c3 === 25;
        gHtml3 += '<div class="orb' + (isHero ? " gold" : " lit") + '"></div>';
      }
      gHtml3 += "</div>";
      visualStage.innerHTML = gHtml3;
      setPills(["EXPONENTIAL", "NEXT ERA", "AI + SILICON"], 2);
    } else {
      cardKicker.textContent = "ROOT MEDIA CLOUD";
      cardTitle.textContent = "भविष्य बनते हुए देख रहे हैं!";
      cardSub.textContent = "Subscribe for More Deep Tech Stories";
      visualStage.innerHTML =
        '<div style="padding:36px 56px;border-radius:999px;background:linear-gradient(135deg,#2563EB,#1D4ED8);color:#fff;font-size:38px;font-weight:800;box-shadow:0 20px 44px rgba(37,99,235,0.38);transform:scale(' +
        (1 + 0.05 * Math.sin(p * Math.PI * 3)).toFixed(3) +
        ');">🔔 SUBSCRIBE • @sanskaroot</div>';
      setPills(["GPT-ADA", "AI CHIPS", "ROOT MEDIA CLOUD"], 0);
    }
  }

  function renderCaptions(t) {
    var pageIdx = -1;
    for (var i = 0; i < pages.length; i++) {
      if (t >= pages[i].start - 0.05 && t <= pages[i].end + 0.1) {
        pageIdx = i;
        break;
      }
    }
    if (pageIdx === -1) {
      if (lastPageIdx !== -1) {
        captionZone.innerHTML = "";
        lastPageIdx = -1;
      }
      return;
    }
    var page = pages[pageIdx];
    if (pageIdx !== lastPageIdx) {
      lastPageIdx = pageIdx;
      captionZone.innerHTML = page.words
        .map(function (w, idx) {
          return '<span class="cap-word' + (w.highlight ? " hi" : "") + '" id="cw-' + idx + '">' + w.word + "</span>";
        })
        .join("");
    }
    for (var j = 0; j < page.words.length; j++) {
      var el = document.getElementById("cw-" + j);
      if (el) {
        if (t >= page.words[j].start - 0.04) {
          el.classList.add("spoken");
        } else {
          el.classList.remove("spoken");
        }
      }
    }
  }

  function renderAt(t) {
    drawBubbles(t);
    progressFill.style.width = ((Math.min(TOTAL, Math.max(0, t)) / TOTAL) * 100).toFixed(2) + "%";

    var curSeg = SEGMENTS[0];
    for (var i = 0; i < SEGMENTS.length; i++) {
      if (t >= SEGMENTS[i].start) curSeg = SEGMENTS[i];
    }

    var localT = Math.max(0, t - curSeg.start);
    if (curSeg.id !== lastSegId) {
      lastSegId = curSeg.id;
      var actNames = {
        1: "ACT 01 • HOOK",
        2: "ACT 02 • VOYAGER",
        3: "ACT 03 • $100M→$28M",
        4: "ACT 04 • GPU SYNC",
        5: "ACT 05 • RISC-V 64",
        6: "ACT 06 • RECURSIVE",
        7: "ACT 07 • FUTURE"
      };
      actBadge.textContent = actNames[curSeg.act] || ("ACT 0" + curSeg.act);
    }

    // Subdivide every segment into ~2.2s visual beats with v7.3 3D rotateY flips
    var numBeats = Math.max(2, Math.round(curSeg.duration / 2.2));
    var beatDur = curSeg.duration / numBeats;
    var beatIdx = Math.min(numBeats - 1, Math.floor(localT / beatDur));
    var beatLocalT = Math.max(0, localT - beatIdx * beatDur);

    if (beatLocalT < 0.42) {
      var k = beatLocalT / 0.42;
      var ease = 1 - Math.pow(1 - k, 3);
      var dir = beatIdx % 2 === 0 ? 1 : -1;
      var flipDeg = (1 - ease) * 42 * dir;
      var sc = 0.88 + 0.12 * ease;
      var tx = (1 - ease) * 34 * dir;
      mainCard.style.transform =
        "translateX(" + tx.toFixed(1) + "px) rotateY(" + flipDeg.toFixed(2) + "deg) scale(" + sc.toFixed(3) + ")";
    } else {
      var breathe = 1 + 0.022 * Math.sin(beatLocalT * 2.8);
      var tilt = Math.sin(beatLocalT * 1.9) * 3.5;
      var panY = Math.cos(beatLocalT * 2.1) * 10;
      mainCard.style.transform =
        "translateY(" + panY.toFixed(1) + "px) rotateY(" + tilt.toFixed(2) + "deg) scale(" + breathe.toFixed(4) + ")";
    }

    // Alternate sleek Dieter-Rams dark hardware card on odd beats of tech/cost acts
    var darkBeat = (curSeg.act === 3 || curSeg.act === 5) && beatIdx % 2 === 1;
    if (darkBeat) {
      mainCard.style.background = "rgba(15, 23, 42, 0.96)";
      mainCard.style.borderColor = "rgba(59, 130, 246, 0.45)";
      cardTitle.style.color = "#F8FAFC";
      cardSub.style.color = "#94A3B8";
    } else {
      mainCard.style.background = "rgba(255, 255, 255, 0.95)";
      mainCard.style.borderColor = "rgba(255, 255, 255, 0.92)";
      cardTitle.style.color = "#0F172A";
      cardSub.style.color = "#475569";
    }

    renderVisual(curSeg, localT);

    // Highlight active pill & subtle visual stage zoom per ~2.2s beat
    var pills = cardPills.querySelectorAll(".tag-pill");
    if (pills.length > 0) {
      for (var pi = 0; pi < pills.length; pi++) {
        if (pi === beatIdx % pills.length) {
          pills[pi].classList.add("active");
        } else {
          pills[pi].classList.remove("active");
        }
      }
    }
    var stageZoom = beatIdx % 2 === 1 ? 1.04 : 1.0;
    visualStage.style.transform = "scale(" + stageZoom + ")";

    renderCaptions(t);
  }

  // Master GSAP timeline driven by HyperFrames
  var master = gsap.timeline({
    paused: true,
    onUpdate: function () {
      renderAt(master.time());
    },
  });
  master.to({}, { duration: TOTAL, ease: "none" });
  window.__timelines = window.__timelines || {};
  window.__timelines["gpt-ada-v7-3"] = master;
  renderAt(0);
})();
