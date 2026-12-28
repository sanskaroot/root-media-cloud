/* Y6-Style (@MeanwhileDivy) 2.5D Layered Compositing + Procedural FX Engine */
window.createY6Engine = function (CUTS, TOTAL) {
  const fxCanvas = document.getElementById("fx");
  const ctx = fxCanvas.getContext("2d");
  const whipEl = document.getElementById("whipStreak");
  const sunEl = document.getElementById("sunBeams");
  const xEl = document.getElementById("redX");
  const xrayBeam = document.getElementById("xrayBeam");
  const sphLabels = document.getElementById("sphLabels");
  const rccbHalo = document.getElementById("rccbHalo");
  const coilHud = document.getElementById("coilHud");
  const coilRightLbl = document.getElementById("coilRightLbl");
  const checkCard = document.getElementById("checkCard");
  const sharePill = document.getElementById("sharePill");

  function seeded(i) {
    const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
    return x - Math.floor(x);
  }
  const motes = Array.from({ length: 44 }, (_, i) => ({
    x: seeded(i * 2) * 720,
    y: seeded(i * 2 + 1) * 1280,
    r: 1.2 + seeded(i * 3) * 2.5,
    sp: 18 + seeded(i * 5) * 32,
  }));

  function drawBolt(x1, y1, x2, y2, seed, branches) {
    ctx.beginPath();
    ctx.moveTo(x1, y1);
    const steps = 8;
    for (let i = 1; i < steps; i++) {
      const f = i / steps;
      const jx = (seeded(seed + i * 13) - 0.5) * 46;
      const jy = (seeded(seed + i * 29) - 0.5) * 36;
      ctx.lineTo(x1 + (x2 - x1) * f + jx, y1 + (y2 - y1) * f + jy);
    }
    ctx.lineTo(x2, y2);
    ctx.strokeStyle = "rgba(125,211,252,0.85)";
    ctx.lineWidth = 7;
    ctx.lineCap = "round";
    ctx.stroke();
    ctx.strokeStyle = "#FFFFFF";
    ctx.lineWidth = 2.6;
    ctx.stroke();
    if (branches) {
      const mx = (x1 + x2) * 0.5 + (seeded(seed + 77) - 0.5) * 28;
      const my = (y1 + y2) * 0.5 + (seeded(seed + 91) - 0.5) * 24;
      drawBolt(mx, my, mx + (seeded(seed + 101) - 0.5) * 130, my + (seeded(seed + 109) - 0.5) * 110, seed + 17, false);
    }
  }

  function drawChevrons(x, dir, color, t, label) {
    ctx.save();
    for (let i = 0; i < 6; i++) {
      const cy = ((i * 155 + (dir < 0 ? -t * 280 : t * 280)) % 920 + 920) % 920 + 180;
      const alpha = Math.sin(((cy - 180) / 920) * Math.PI);
      ctx.strokeStyle = color;
      ctx.globalAlpha = Math.max(0.15, alpha * 0.95);
      ctx.lineWidth = 6;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.beginPath();
      if (dir < 0) {
        ctx.moveTo(x - 16, cy + 12);
        ctx.lineTo(x, cy - 8);
        ctx.lineTo(x + 16, cy + 12);
      } else {
        ctx.moveTo(x - 16, cy - 12);
        ctx.lineTo(x, cy + 8);
        ctx.lineTo(x + 16, cy - 12);
      }
      ctx.stroke();
    }
    ctx.restore();
  }

  return function syncAll(t) {
    let ci = 0;
    for (let i = 0; i < CUTS.length; i++) if (t >= CUTS[i].start) ci = i;
    const c = CUTS[ci];
    const u = Math.max(0, Math.min(1, (t - c.start) / Math.max(0.1, c.dur)));

    // Whip-pan streak flash during first 0.22s and last 0.14s of each cut
    const whipIn = Math.max(0, 1 - (t - c.start) / 0.22);
    const whipOut = Math.max(0, 1 - (c.end - t) / 0.14);
    const whip = Math.max(whipIn, whipOut);
    whipEl.style.opacity = (whip * 0.85).toFixed(2);
    whipEl.style.transform = `translateX(${((whipIn - whipOut) * 180).toFixed(1)}px)`;

    // Diagonal sunbeams sway gently across every frame
    sunEl.style.transform = `translateX(${(Math.sin(t * 0.7) * 28).toFixed(1)}px) rotate(-26deg)`;

    // Toggle per-cut HUD overlays
    xEl.classList.toggle("on", ci === 1);
    if (ci === 1) {
      const bounce = Math.min(1, u * 4.5);
      const sc = bounce < 0.7 ? bounce * 1.65 : 1.15 - (bounce - 0.7) * 0.5;
      xEl.style.transform = `translate(-50%,-50%) scale(${sc.toFixed(3)})`;
    }

    xrayBeam.classList.toggle("on", ci === 2);
    if (ci === 2) {
      xrayBeam.style.transform = `translateY(${(-220 + u * 860).toFixed(1)}px) rotate(-18deg)`;
    }

    sphLabels.classList.toggle("on", ci === 3);
    rccbHalo.classList.toggle("on", ci === 4);
    if (ci === 4) {
      const pulse = 1 + 0.18 * Math.sin(t * 14);
      rccbHalo.style.transform = `translate(-50%,-50%) scale(${pulse.toFixed(2)})`;
    }

    coilHud.classList.toggle("on", ci === 5);
    if (ci === 5) {
      const leak = u > 0.52;
      coilRightLbl.textContent = leak ? "4.97A ↓ (30mA LEAK!)" : "5.00A ↓";
      coilRightLbl.classList.toggle("alert", leak);
    }

    checkCard.classList.toggle("on", ci === 7);
    sharePill.classList.toggle("on", ci === 7 && u > 0.45);
    if (ci === 7) {
      for (let k = 0; k < 3; k++) {
        const ck = document.getElementById("ck" + k);
        const prog = Math.max(0, Math.min(1, (u - (0.12 + k * 0.18)) / 0.18));
        if (ck) ck.style.strokeDashoffset = (48 * (1 - prog)).toFixed(1);
      }
    }

    // Canvas2D Effects: Dust Motes + Lightning + CT Chevrons + Plasma Spark
    ctx.clearRect(0, 0, 720, 1280);
    for (let i = 0; i < motes.length; i++) {
      const m = motes[i];
      const mx = (m.x + t * m.sp * 0.45) % 720;
      const my = ((m.y - t * m.sp) % 1280 + 1280) % 1280;
      ctx.beginPath();
      ctx.arc(mx, my, m.r, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(255,244,210,${(0.16 + 0.25 * Math.abs(Math.sin(t * 2 + i))).toFixed(2)})`;
      ctx.fill();
    }

    if (ci === 0) {
      // Crackling electric bolts around mixer handle & fingers
      const frame = Math.floor(t * 24);
      drawBolt(260, 415, 430, 455, frame * 7, true);
      drawBolt(295, 515, 415, 495, frame * 11 + 3, true);
      // Electric impact glow
      const g = ctx.createRadialGradient(360, 465, 8, 360, 465, 130);
      g.addColorStop(0, `rgba(125,211,252,${(0.35 + 0.25 * Math.abs(Math.sin(t * 32))).toFixed(2)})`);
      g.addColorStop(1, "rgba(125,211,252,0)");
      ctx.fillStyle = g;
      ctx.fillRect(200, 320, 320, 300);
    } else if (ci === 5) {
      const leak = u > 0.52;
      drawChevrons(262, -1, "#FED7AA", t);
      drawChevrons(430, 1, leak ? "#FCA5A5" : "#BAE6FD", t);
    } else if (ci === 6) {
      // Bright pulsing plasma arc at copper switch gap
      const frame = Math.floor(t * 28);
      drawBolt(268, 520, 455, 650, frame * 13, true);
      const g = ctx.createRadialGradient(360, 585, 6, 360, 585, 165);
      g.addColorStop(0, `rgba(186,230,253,${(0.55 + 0.35 * Math.abs(Math.sin(t * 40))).toFixed(2)})`);
      g.addColorStop(1, "rgba(56,189,248,0)");
      ctx.fillStyle = g;
      ctx.fillRect(160, 400, 400, 380);
    }
  };
};
