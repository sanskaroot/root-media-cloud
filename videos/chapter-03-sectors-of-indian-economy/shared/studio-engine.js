/* Shared Studio Engine — Three.js + GSAP + Consistent Indian Female Educator */
(function (global) {
  function mountEducator(containerSelector) {
    const el = document.querySelector(containerSelector);
    if (!el) return;
    el.innerHTML = `
      <svg viewBox="0 0 280 400" width="100%" height="100%" aria-label="Indian Female Educator in Formal Blazer">
        <defs>
          <linearGradient id="blazerGrad" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#1e3a5f"/>
            <stop offset="100%" stop-color="#0f2038"/>
          </linearGradient>
          <linearGradient id="shirtGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f8fafc"/>
            <stop offset="100%" stop-color="#dbeafe"/>
          </linearGradient>
          <linearGradient id="skinGrad" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#d89b72"/>
            <stop offset="100%" stop-color="#bd7c54"/>
          </linearGradient>
          <linearGradient id="hairGrad" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#1c1917"/>
            <stop offset="100%" stop-color="#0c0a09"/>
          </linearGradient>
        </defs>
        <g id="edu-body">
          <!-- Back hair -->
          <path d="M90 88 Q74 150 82 215 L198 215 Q206 150 190 88 Z" fill="url(#hairGrad)"/>
          <!-- Torso & Formal Blazer -->
          <path d="M52 400 L66 250 Q74 218 112 210 L168 210 Q206 218 214 250 L228 400 Z" fill="url(#blazerGrad)" stroke="#38bdf8" stroke-opacity="0.28" stroke-width="1.5"/>
          <!-- Inner Shirt V -->
          <polygon points="116,210 164,210 140,305" fill="url(#shirtGrad)"/>
          <!-- Blazer Lapels -->
          <polygon points="112,210 92,262 128,312 140,305" fill="#162d4c"/>
          <polygon points="168,210 188,262 152,312 140,305" fill="#162d4c"/>
          <!-- Gold Lapel Pin -->
          <circle cx="174" cy="256" r="4.5" fill="#fbbf24"/>
          <!-- Left Arm (resting) -->
          <path d="M66 248 Q42 315 58 395 L84 395 Q76 325 90 265 Z" fill="#152b47"/>
          <!-- Right Arm (animated pointer gesture) -->
          <g id="edu-arm" style="transform-origin: 196px 245px;">
            <path d="M196 244 Q236 232 258 198 L266 212 Q242 256 200 268 Z" fill="#1e3a5f"/>
            <!-- Hand -->
            <ellipse cx="264" cy="202" rx="10" ry="8" fill="url(#skinGrad)"/>
            <line x1="266" y1="200" x2="277" y2="192" stroke="#d89b72" stroke-width="4" stroke-linecap="round"/>
          </g>
          <!-- Neck -->
          <rect x="126" y="182" width="28" height="34" rx="10" fill="url(#skinGrad)"/>
          <!-- Head Group -->
          <g id="edu-head" style="transform-origin: 140px 184px;">
            <!-- Face -->
            <ellipse cx="140" cy="132" rx="44" ry="52" fill="url(#skinGrad)"/>
            <!-- Hair Top & Side Part -->
            <path d="M94 128 Q94 70 140 68 Q186 70 186 128 Q174 96 144 92 Q112 94 94 128 Z" fill="url(#hairGrad)"/>
            <!-- Bindi -->
            <circle cx="140" cy="116" r="2.6" fill="#991b1b"/>
            <!-- Eyebrows -->
            <path d="M114 114 Q124 109 133 113" fill="none" stroke="#1c1917" stroke-width="2.8" stroke-linecap="round"/>
            <path d="M147 113 Q156 109 166 114" fill="none" stroke="#1c1917" stroke-width="2.8" stroke-linecap="round"/>
            <!-- Eyes -->
            <ellipse cx="123" cy="124" rx="6" ry="4.5" fill="#fff"/>
            <circle cx="124" cy="124" r="3" fill="#1c1917"/>
            <ellipse cx="157" cy="124" rx="6" ry="4.5" fill="#fff"/>
            <circle cx="156" cy="124" r="3" fill="#1c1917"/>
            <!-- Nose -->
            <path d="M140 125 L137 141 L143 142" fill="none" stroke="#9a5c3a" stroke-width="2" stroke-linecap="round"/>
            <!-- Confident Smile -->
            <path d="M128 154 Q140 163 152 154" fill="none" stroke="#7c2d12" stroke-width="2.8" stroke-linecap="round"/>
            <!-- Gold Stud Earrings -->
            <circle cx="96" cy="142" r="3.5" fill="#fbbf24"/>
            <circle cx="184" cy="142" r="3.5" fill="#fbbf24"/>
          </g>
        </g>
      </svg>
    `;
  }

  function createStudio3D(canvasSelector, buildFn) {
    const canvas = document.querySelector(canvasSelector);
    const W = 1280, H = 720;
    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
    renderer.setPixelRatio(1);
    renderer.setSize(W, H, false);
    renderer.setClearColor(0x060d1a, 0);

    const scene = new THREE.Scene();
    scene.fog = new THREE.FogExp2(0x060d1a, 0.022);

    const camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 200);
    camera.position.set(0, 2.4, 15.5);
    camera.lookAt(0, 0.6, 0);

    // Rich cinematic lighting
    scene.add(new THREE.HemisphereLight(0xbae6fd, 0x0b1628, 1.35));
    const keyLight = new THREE.DirectionalLight(0xffe4b5, 2.1);
    keyLight.position.set(-6, 10, 12);
    scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(0x38bdf8, 1.6);
    rimLight.position.set(9, 6, -8);
    scene.add(rimLight);

    // Subtle reflective studio floor grid
    const grid = new THREE.GridHelper(44, 28, 0x1e4976, 0x0f2544);
    grid.position.y = -2.4;
    grid.material.opacity = 0.35;
    grid.material.transparent = true;
    scene.add(grid);

    // Deterministic ambient floating data particles (no Math.random!)
    const particleGroup = new THREE.Group();
    const pGeo = new THREE.SphereGeometry(0.045, 8, 8);
    const pMatA = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.45 });
    const pMatB = new THREE.MeshBasicMaterial({ color: 0xfbbf24, transparent: true, opacity: 0.4 });
    const particles = [];
    for (let i = 0; i < 36; i++) {
      const m = new THREE.Mesh(pGeo, i % 3 === 0 ? pMatB : pMatA);
      const px = Math.sin(i * 1.73) * 11;
      const py = Math.cos(i * 2.19) * 4.2 + 1.0;
      const pz = Math.sin(i * 0.91) * 7 - 3;
      m.position.set(px, py, pz);
      particleGroup.add(m);
      particles.push({ mesh: m, bx: px, by: py, bz: pz, idx: i });
    }
    scene.add(particleGroup);

    const customUpdate = buildFn ? buildFn(scene, camera) : null;

    function renderAt(t, progress) {
      for (const p of particles) {
        p.mesh.position.y = p.by + Math.sin(t * 1.1 + p.idx * 0.7) * 0.28;
        p.mesh.position.x = p.bx + Math.cos(t * 0.6 + p.idx * 0.5) * 0.18;
      }
      if (customUpdate) customUpdate(t, progress, camera, scene);
      renderer.render(scene, camera);
    }

    renderAt(0, 0);
    return { scene, camera, renderer, renderAt };
  }

  function createClipTimeline(duration, studio3D) {
    window.__timelines = window.__timelines || {};
    const tl = gsap.timeline({
      paused: true,
      onUpdate: function () {
        if (studio3D) {
          studio3D.renderAt(tl.time(), tl.progress());
        }
      }
    });

    // Progress bar
    const fill = document.querySelector(".clip-progress-fill");
    if (fill) {
      tl.to(fill, { width: "100%", duration: duration, ease: "none" }, 0);
    }

    // Subtle deterministic educator motion across 10s
    if (document.querySelector("#edu-body")) {
      tl.to("#edu-body", { y: -4, duration: 2.5, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0);
      tl.to("#edu-head", { rotation: 2.5, duration: 1.8, yoyo: true, repeat: 4, ease: "sine.inOut" }, 0.4);
      tl.to("#edu-arm", { rotation: -10, duration: 1.2, yoyo: true, repeat: 5, ease: "power1.inOut" }, 0.8);
    }

    window.__timelines.root = tl;
    return tl;
  }

  global.StudioEngine = {
    mountEducator,
    createStudio3D,
    createClipTimeline
  };
})(window);
