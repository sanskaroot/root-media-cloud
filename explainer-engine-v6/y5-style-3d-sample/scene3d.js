/* Y5-Style PBR 3D Cutaway Scene Engine (Upgraded Framing, Anatomical X-Ray & Multi-Layer Cutaway) */
window.createY5Scene3D = function (canvas, CUTS, CAPS, TOTAL) {
  function makeCanvas(w, h, fn) {
    const c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    fn(c.getContext("2d"), w, h);
    return c;
  }

  function studioEnvTex() {
    const c = makeCanvas(256, 128, (g, w, h) => {
      const bg = g.createLinearGradient(0, 0, 0, h);
      bg.addColorStop(0, "#243044");
      bg.addColorStop(0.5, "#0b1018");
      bg.addColorStop(1, "#040608");
      g.fillStyle = bg;
      g.fillRect(0, 0, w, h);
      g.fillStyle = "rgba(255,244,218,0.92)";
      g.fillRect(68, 10, 120, 24);
      g.fillStyle = "rgba(56,189,248,0.9)";
      g.fillRect(8, 34, 24, 62);
      g.fillStyle = "rgba(249,115,22,0.9)";
      g.fillRect(224, 34, 24, 62);
    });
    const t = new THREE.CanvasTexture(c);
    t.mapping = THREE.EquirectangularReflectionMapping;
    return t;
  }

  function kevlarTex() {
    const c = makeCanvas(256, 256, (g, w, h) => {
      g.fillStyle = "#9E8040";
      g.fillRect(0, 0, w, h);
      for (let y = 0; y < h; y += 8) {
        for (let x = 0; x < w; x += 8) {
          const alt = ((x + y) / 8) % 2 === 0;
          g.fillStyle = alt ? "#D1B064" : "#755A25";
          g.fillRect(x + 1, y + 1, 6, 6);
          g.fillStyle = "rgba(255,245,200,0.22)";
          if (alt) g.fillRect(x + 1, y + 1, 6, 2);
          else g.fillRect(x + 1, y + 1, 2, 6);
        }
      }
    });
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(4, 4);
    return t;
  }

  function brushedTex() {
    const c = makeCanvas(256, 256, (g, w, h) => {
      g.fillStyle = "#888F98";
      g.fillRect(0, 0, w, h);
      for (let i = 0; i < 700; i++) {
        const y = Math.floor((((Math.sin(i * 71.3) * 43758.54) % 1) + 1) % 1 * h);
        g.fillStyle = i % 2 === 0 ? "rgba(255,255,255,0.11)" : "rgba(0,0,0,0.14)";
        g.fillRect(0, y, w, 1);
      }
    });
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    return t;
  }

  function foamTex() {
    const c = makeCanvas(256, 256, (g, w, h) => {
      g.fillStyle = "#2A313E";
      g.fillRect(0, 0, w, h);
      for (let i = 0; i < 1800; i++) {
        const x = (((Math.sin(i * 12.9898) * 43758.54) % 1) + 1) % 1 * w;
        const y = (((Math.sin(i * 78.233) * 43758.54) % 1) + 1) % 1 * h;
        g.fillStyle = i % 3 === 0 ? "rgba(0,0,0,0.55)" : "rgba(255,255,255,0.10)";
        g.beginPath();
        g.arc(x, y, 1.5 + (i % 3), 0, Math.PI * 2);
        g.fill();
      }
    });
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    return t;
  }

  function hazardTex() {
    const c = makeCanvas(256, 64, (g, w, h) => {
      g.fillStyle = "#EAB308";
      g.fillRect(0, 0, w, h);
      g.fillStyle = "#111827";
      for (let x = -64; x < w + 64; x += 32) {
        g.beginPath();
        g.moveTo(x, 0);
        g.lineTo(x + 16, 0);
        g.lineTo(x - 16, h);
        g.lineTo(x - 32, h);
        g.closePath();
        g.fill();
      }
    });
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    return t;
  }

  const ledCanvas = document.createElement("canvas");
  ledCanvas.width = 256;
  ledCanvas.height = 96;
  const ledCtx = ledCanvas.getContext("2d");
  const ledTex = new THREE.CanvasTexture(ledCanvas);
  let lastLed = "";
  function drawLed(txt) {
    if (txt === lastLed) return;
    lastLed = txt;
    ledCtx.fillStyle = "#090304";
    ledCtx.fillRect(0, 0, 256, 96);
    ledCtx.strokeStyle = "#7F1D1D";
    ledCtx.lineWidth = 5;
    ledCtx.strokeRect(4, 4, 248, 88);
    ledCtx.font = "900 58px monospace";
    ledCtx.textAlign = "center";
    ledCtx.textBaseline = "middle";
    ledCtx.fillStyle = "#FF3B3B";
    ledCtx.fillText(txt, 128, 50);
    ledTex.needsUpdate = true;
  }
  drawLed("00:03");

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(720, 1280, false);
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.24;

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x06080b);
  scene.fog = new THREE.FogExp2(0x06080b, 0.036);
  scene.environment = studioEnvTex();

  const camera = new THREE.PerspectiveCamera(38, 720 / 1280, 0.1, 100);

  const keyLight = new THREE.DirectionalLight(0xfff1d6, 3.0);
  keyLight.position.set(4, 7, 6);
  scene.add(keyLight);
  const rimCyan = new THREE.DirectionalLight(0x38bdf8, 2.0);
  rimCyan.position.set(-5, 3, -4);
  scene.add(rimCyan);
  const rimAmber = new THREE.PointLight(0xff5a1f, 12, 18);
  rimAmber.position.set(2.8, 0.2, 2.8);
  scene.add(rimAmber);
  scene.add(new THREE.HemisphereLight(0x475569, 0x05070a, 1.0));

  const metalBmp = brushedTex();
  const kevTex = kevlarTex();
  const fmTex = foamTex();
  const hazTex = hazardTex();

  // Tactical Grid Ground Floor
  const floor = new THREE.Mesh(
    new THREE.PlaneGeometry(36, 36),
    new THREE.MeshStandardMaterial({ color: 0x0b0f16, roughness: 0.28, metalness: 0.45, bumpMap: metalBmp, bumpScale: 0.015 })
  );
  floor.rotation.x = -Math.PI / 2;
  floor.position.y = -1.65;
  scene.add(floor);

  const floorGrid = new THREE.GridHelper(24, 32, 0x1e293b, 0x0f172a);
  floorGrid.position.y = -1.64;
  scene.add(floorGrid);

  // --- Group A: Full 00:03 Rugged Tactical Bomb Case ---
  const bombGroup = new THREE.Group();
  const caseMat = new THREE.MeshStandardMaterial({ color: 0x222936, roughness: 0.36, metalness: 0.68, bumpMap: metalBmp, bumpScale: 0.02 });
  const bombBody = new THREE.Mesh(new THREE.BoxGeometry(2.1, 0.92, 1.38), caseMat);
  bombGroup.add(bombBody);
  // Top armor lid ribs
  for (let i = -2; i <= 2; i++) {
    const rib = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.08, 1.25), new THREE.MeshStandardMaterial({ color: 0x111827, roughness: 0.45, metalness: 0.7 }));
    rib.position.set(i * 0.42, 0.48, 0);
    bombGroup.add(rib);
  }
  const hazMat = new THREE.MeshStandardMaterial({ map: hazTex, roughness: 0.45, metalness: 0.2 });
  [-0.98, 0.98].forEach((x) => {
    const s = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.94, 1.40), hazMat);
    s.position.x = x;
    bombGroup.add(s);
  });
  // Front-angled LED Display facing camera clearly!
  const ledMesh = new THREE.Mesh(new THREE.PlaneGeometry(1.18, 0.46), new THREE.MeshBasicMaterial({ map: ledTex }));
  ledMesh.position.set(0, 0.05, 0.70);
  bombGroup.add(ledMesh);
  // Glowing red beacon
  const beacon = new THREE.Mesh(new THREE.SphereGeometry(0.11, 14, 14), new THREE.MeshBasicMaterial({ color: 0xff2222 }));
  beacon.position.set(0.65, 0.56, 0.35);
  bombGroup.add(beacon);
  // Wires on top
  [
    [0xdc2626, -0.35],
    [0x2563eb, 0.35],
    [0xeab308, 0],
  ].forEach(([col, x]) => {
    const crv = new THREE.CatmullRomCurve3([
      new THREE.Vector3(x, 0.48, -0.45),
      new THREE.Vector3(x * 1.45, 0.95, -0.1),
      new THREE.Vector3(x * 0.7, 0.48, 0.25),
    ]);
    bombGroup.add(new THREE.Mesh(new THREE.TubeGeometry(crv, 18, 0.036, 8, false), new THREE.MeshStandardMaterial({ color: col, roughness: 0.32, metalness: 0.25 })));
  });
  bombGroup.position.set(0, -0.95, 0);
  scene.add(bombGroup);

  // --- Group B: Horizontal Ground Shockwave + Mach Rings + Debris ---
  const blastGroup = new THREE.Group();
  const coreBlast = new THREE.Mesh(new THREE.SphereGeometry(0.5, 22, 22), new THREE.MeshBasicMaterial({ color: 0xff9f43, transparent: true, opacity: 0.95 }));
  coreBlast.position.y = -0.8;
  blastGroup.add(coreBlast);

  const swOuter = new THREE.Mesh(
    new THREE.TorusGeometry(1.0, 0.07, 16, 64),
    new THREE.MeshBasicMaterial({ color: 0xffedd5, transparent: true, opacity: 0.9 })
  );
  swOuter.rotation.x = Math.PI / 2;
  swOuter.position.y = -1.25;
  blastGroup.add(swOuter);

  const swInner = new THREE.Mesh(
    new THREE.TorusGeometry(0.7, 0.14, 16, 64),
    new THREE.MeshBasicMaterial({ color: 0xf97316, transparent: true, opacity: 0.65 })
  );
  swInner.rotation.x = Math.PI / 2;
  swInner.position.y = -1.15;
  blastGroup.add(swInner);

  const dust = [];
  const dGeo = new THREE.DodecahedronGeometry(0.065, 0);
  const dMat = new THREE.MeshStandardMaterial({ color: 0xfb923c, emissive: 0xea580c, emissiveIntensity: 1.4, roughness: 0.35, metalness: 0.85 });
  for (let i = 0; i < 40; i++) {
    const a = (i / 40) * Math.PI * 2;
    const sp = 1.2 + (i % 6) * 0.45;
    const vy = 0.25 + (i % 5) * 0.32;
    const m = new THREE.Mesh(dGeo, dMat);
    blastGroup.add(m);
    dust.push({ m, a, sp, vy });
  }
  scene.add(blastGroup);

  // --- Group C: Anatomical X-Ray Torso + Spine + Bilateral Ribs + Multi-Lobe Lungs ---
  const xrayGroup = new THREE.Group();
  const shellMat = new THREE.MeshStandardMaterial({ color: 0x1e40af, emissive: 0x0ea5e9, emissiveIntensity: 0.25, transparent: true, opacity: 0.16, wireframe: true });
  const torsoShell = new THREE.Mesh(new THREE.CylinderGeometry(1.02, 0.82, 2.35, 18, 8, true), shellMat);
  xrayGroup.add(torsoShell);

  const boneMat = new THREE.MeshStandardMaterial({ color: 0x93c5fd, emissive: 0x2563eb, emissiveIntensity: 0.8, transparent: true, opacity: 0.58 });
  // Spine + Sternum
  const spine = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.10, 2.0, 10), boneMat);
  spine.position.z = -0.52;
  xrayGroup.add(spine);
  const sternum = new THREE.Mesh(new THREE.BoxGeometry(0.14, 1.35, 0.08), boneMat);
  sternum.position.set(0, 0.15, 0.52);
  xrayGroup.add(sternum);

  for (let i = 0; i < 7; i++) {
    const rib = new THREE.Mesh(new THREE.TorusGeometry(0.74 - Math.abs(i - 2.5) * 0.04, 0.036, 8, 32, Math.PI * 1.48), boneMat);
    rib.rotation.x = Math.PI / 2;
    rib.rotation.z = -Math.PI * 0.24;
    rib.position.y = 0.72 - i * 0.22;
    xrayGroup.add(rib);
  }
  // Trachea + Multi-Lobe Lungs
  const lungMat = new THREE.MeshStandardMaterial({ color: 0xff4d4d, emissive: 0xdc2626, emissiveIntensity: 1.5, transparent: true, opacity: 0.85 });
  const trachea = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.65, 10), lungMat);
  trachea.position.set(0, 0.78, 0.05);
  xrayGroup.add(trachea);
  [-0.31, 0.31].forEach((x) => {
    const upper = new THREE.Mesh(new THREE.SphereGeometry(0.26, 16, 16), lungMat);
    upper.scale.set(0.85, 1.15, 0.75);
    upper.position.set(x, 0.32, 0.05);
    const lower = new THREE.Mesh(new THREE.SphereGeometry(0.31, 16, 16), lungMat);
    lower.scale.set(0.95, 1.25, 0.82);
    lower.position.set(x * 1.08, -0.05, 0.03);
    xrayGroup.add(upper, lower);
  });
  // Horizontal red laser scan plane inside X-ray
  const scanRing = new THREE.Mesh(new THREE.RingGeometry(0.88, 0.96, 36), new THREE.MeshBasicMaterial({ color: 0x38bdf8, side: THREE.DoubleSide, transparent: true, opacity: 0.85 }));
  scanRing.rotation.x = Math.PI / 2;
  xrayGroup.add(scanRing);
  xrayGroup.position.set(0, 0.05, 0);
  scene.add(xrayGroup);

  // --- Group D: 3-Layer Armor Cutaway (Wide Side-View Framing!) ---
  const armorGroup = new THREE.Group();
  armorGroup.scale.setScalar(0.76);

  const plateShape = new THREE.Shape();
  plateShape.moveTo(-0.76, -0.88);
  plateShape.lineTo(0.76, -0.88);
  plateShape.lineTo(0.88, 0.42);
  plateShape.lineTo(0.42, 0.92);
  plateShape.lineTo(-0.42, 0.92);
  plateShape.lineTo(-0.88, 0.42);
  plateShape.closePath();
  const plateGeo = new THREE.ExtrudeGeometry(plateShape, { depth: 0.16, bevelEnabled: true, bevelThickness: 0.05, bevelSize: 0.04, bevelSegments: 3 });
  plateGeo.center();
  const plateMesh = new THREE.Mesh(plateGeo, new THREE.MeshStandardMaterial({ color: 0xd1d5db, roughness: 0.28, metalness: 0.72, bumpMap: metalBmp, bumpScale: 0.025 }));
  armorGroup.add(plateMesh);
  [
    [-0.56, 0.55],
    [0.56, 0.55],
    [-0.56, -0.6],
    [0.56, -0.6],
  ].forEach(([x, y]) => {
    const r = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.045, 0.24, 12), new THREE.MeshStandardMaterial({ color: 0x374151, metalness: 0.9, roughness: 0.2 }));
    r.rotation.x = Math.PI / 2;
    r.position.set(x, y, 0);
    plateMesh.add(r);
  });

  const foamMesh = new THREE.Mesh(new THREE.BoxGeometry(1.54, 1.60, 0.28), new THREE.MeshStandardMaterial({ color: 0x334155, roughness: 0.9, metalness: 0.08, bumpMap: fmTex, bumpScale: 0.045 }));
  armorGroup.add(foamMesh);

  const kevGroup = new THREE.Group();
  const kevMat = new THREE.MeshStandardMaterial({ map: kevTex, bumpMap: kevTex, bumpScale: 0.035, roughness: 0.62, metalness: 0.15 });
  const kevLayers = [];
  for (let i = 0; i < 7; i++) {
    const kl = new THREE.Mesh(new THREE.BoxGeometry(1.50, 1.56, 0.04), kevMat);
    kevGroup.add(kl);
    kevLayers.push(kl);
  }
  armorGroup.add(kevGroup);

  const deflectArc = new THREE.Mesh(new THREE.TorusGeometry(0.92, 0.055, 12, 44, Math.PI), new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0 }));
  deflectArc.rotation.y = Math.PI / 2;
  armorGroup.add(deflectArc);

  const shrapGroup = new THREE.Group();
  const shrap = [];
  for (let i = 0; i < 14; i++) {
    const sp = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.26, 5), new THREE.MeshStandardMaterial({ color: 0xfef08a, emissive: 0xf97316, emissiveIntensity: 1.7, metalness: 0.9, roughness: 0.2 }));
    sp.rotation.x = Math.PI / 2;
    const rx = ((i % 5) - 2) * 0.24;
    const ry = (Math.floor(i / 5) - 1) * 0.32;
    shrapGroup.add(sp);
    shrap.push({ sp, rx, ry });
  }
  armorGroup.add(shrapGroup);
  armorGroup.position.set(0, 0.15, 0);
  scene.add(armorGroup);

  const badgeEl = document.getElementById("badgeEl");
  const subLblEl = document.getElementById("subLbl");
  const ptrArrow = document.getElementById("ptrArrow");
  const subTextEl = document.getElementById("subText");
  let lastCap = -1;

  return function syncAll(t) {
    let ci = 0;
    for (let i = 0; i < CUTS.length; i++) if (t >= CUTS[i].start) ci = i;
    const c = CUTS[ci];
    const u = Math.max(0, Math.min(1, (t - c.start) / Math.max(0.1, c.dur)));

    badgeEl.textContent = c.badge;
    subLblEl.textContent = c.sub;
    ptrArrow.classList.toggle("on", c.arrow !== "none");
    ptrArrow.style.transform = c.arrow === "left" ? "translateX(-50%) rotate(25deg)" : "translateX(-50%) rotate(0deg)";

    if (t < 7.0) drawLed("00:03");
    else if (t < 18.0) drawLed("00:02");
    else drawLed("00:01");

    bombGroup.visible = ci === 0 || ci === 6;
    blastGroup.visible = ci === 1;
    xrayGroup.visible = ci === 2;
    armorGroup.visible = ci >= 3;
    shrapGroup.visible = ci === 5;

    if (ci === 0) {
      // Wide clean hero sweep around full Bomb Case
      camera.position.set(-1.3 + u * 2.6, 1.35 - u * 0.25, 5.2 - u * 0.6);
      camera.lookAt(0, -0.75, 0);
      bombGroup.position.set(0, -0.95, 0);
      bombGroup.rotation.y = -0.22 + u * 0.44;
      beacon.visible = Math.sin(t * 14) > 0;
    } else if (ci === 1) {
      const shk = Math.sin(t * 48) * Math.exp(-u * 4) * 0.08;
      camera.position.set(shk, 1.65 + shk, 6.2 - u * 1.1);
      camera.lookAt(0, -0.8, 0);
      coreBlast.scale.setScalar(0.8 + u * 2.8);
      coreBlast.material.opacity = Math.max(0, 1 - u * 1.15);
      swOuter.scale.setScalar(0.4 + u * 4.4);
      swOuter.material.opacity = Math.max(0, 0.9 - u * 0.85);
      swInner.scale.setScalar(0.3 + u * 3.6);
      swInner.material.opacity = Math.max(0, 0.7 - u * 0.7);
      dust.forEach((d) => d.m.position.set(Math.cos(d.a) * d.sp * u * 2.4, -1.2 + d.vy * u * 2.4, Math.sin(d.a) * d.sp * u * 2.4));
    } else if (ci === 2) {
      camera.position.set(-0.9 + u * 1.8, 0.25, 5.0 - u * 0.55);
      camera.lookAt(0, 0.08, 0);
      xrayGroup.rotation.y = -0.35 + u * 0.7;
      scanRing.position.y = -0.9 + u * 1.85;
      lungMat.emissiveIntensity = 1.0 + 1.8 * Math.abs(Math.sin(u * Math.PI * 3));
    } else if (ci === 3) {
      // Wide side-quarter view showing ALL 3 separated layers + deflected wave
      camera.position.set(4.5 - u * 0.4, 0.95, 4.3 - u * 0.35);
      camera.lookAt(0, 0.12, 0.2);
      plateMesh.position.z = 1.15 + u * 0.25;
      foamMesh.scale.z = 1;
      foamMesh.position.z = 0.05;
      kevLayers.forEach((k, idx) => (k.position.z = -0.65 - idx * 0.12));
      deflectArc.material.opacity = Math.sin(u * Math.PI) * 0.95;
      deflectArc.position.z = plateMesh.position.z + 0.4 + u * 0.7;
      deflectArc.scale.setScalar(0.65 + u * 0.65);
    } else if (ci === 4) {
      camera.position.set(4.1, 0.72, 3.85 - u * 0.4);
      camera.lookAt(0, 0.12, -0.05);
      plateMesh.position.z = 1.35;
      const comp = 1 - 0.48 * Math.sin(u * Math.PI);
      foamMesh.scale.z = comp;
      foamMesh.position.z = 0.05 - (1 - comp) * 0.14;
      kevLayers.forEach((k, idx) => (k.position.z = -0.65 - idx * 0.12));
      deflectArc.material.opacity = 0;
    } else if (ci === 5) {
      camera.position.set(4.2 - u * 0.45, 0.85, 4.1 - u * 0.3);
      camera.lookAt(0, 0.12, -0.45);
      plateMesh.position.z = 1.45;
      foamMesh.scale.z = 1;
      foamMesh.position.z = 0.35;
      kevLayers.forEach((k, idx) => (k.position.z = -0.35 - idx * 0.22 * Math.min(1, u * 1.5)));
      shrap.forEach((s) => {
        const prog = Math.min(1, u * 1.25);
        s.sp.position.set(s.rx, s.ry, 1.9 - prog * 2.25);
      });
    } else {
      // Wide Hero Reveal: 3-Layer Armor hovering cleanly above 00:01 Bomb Case
      const snap = 1 - Math.min(1, u * 1.5);
      camera.position.set(-1.1 + u * 2.2, 0.45, 6.25 - u * 0.4);
      camera.lookAt(0, -0.32, 0);
      armorGroup.position.set(0, 0.28, 0);
      plateMesh.position.z = 0.22 + snap * 0.85;
      foamMesh.scale.z = 1;
      foamMesh.position.z = 0.02 + snap * 0.25;
      kevLayers.forEach((k, idx) => (k.position.z = -0.16 - idx * 0.042 - snap * idx * 0.10));
      bombGroup.position.set(0, -1.32, 0.1);
      bombGroup.rotation.y = 0.18 - u * 0.36;
      beacon.visible = Math.sin(t * 18) > 0;
    }

    rimAmber.intensity = 8 + 6 * Math.sin(t * 4);
    renderer.render(scene, camera);

    let capIdx = 0;
    for (let i = 0; i < CAPS.length; i++) if (t >= CAPS[i].start) capIdx = i;
    const grp = CAPS[capIdx];
    if (grp) {
      if (capIdx !== lastCap) {
        lastCap = capIdx;
        subTextEl.innerHTML = grp.words.map((w, wi) => `<span class="sw" id="sw-${capIdx}-${wi}">${w.word}</span>`).join("");
      }
      for (let wi = 0; wi < grp.words.length; wi++) {
        const el = document.getElementById("sw-" + capIdx + "-" + wi);
        const w = grp.words[wi];
        if (el) el.classList.toggle("hi", t >= w.start && t <= w.end);
      }
    }
  };
};
