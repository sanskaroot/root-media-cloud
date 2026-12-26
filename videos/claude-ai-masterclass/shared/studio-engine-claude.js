/* Claude AI Masterclass — Deterministic Three.js Navy Studio + Expressive Educator */
(function (global) {
  function mountEducator(containerSelector) {
    const el = document.querySelector(containerSelector);
    if (!el) return;
    el.innerHTML = `
      <svg viewBox="0 0 300 420" width="100%" height="100%" aria-label="Indian Female Educator">
        <defs>
          <linearGradient id="cBlazer" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#1e40af"/>
            <stop offset="60%" stop-color="#1e3a8a"/>
            <stop offset="100%" stop-color="#0f172a"/>
          </linearGradient>
          <linearGradient id="cBlazerDark" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#172554"/>
            <stop offset="100%" stop-color="#020617"/>
          </linearGradient>
          <linearGradient id="cTop" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#f8fafc"/>
            <stop offset="100%" stop-color="#dbeafe"/>
          </linearGradient>
          <linearGradient id="cSkin" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#e3a882"/>
            <stop offset="100%" stop-color="#c98862"/>
          </linearGradient>
          <linearGradient id="cHair" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#292524"/>
            <stop offset="100%" stop-color="#0c0a09"/>
          </linearGradient>
        </defs>
        <g id="edu-body">
          <path d="M84 96 Q62 162 72 246 Q100 264 150 262 Q200 264 224 246 Q234 162 212 96 Z" fill="url(#cHair)"/>
          <path d="M116 216 L180 216 L188 335 L108 335 Z" fill="url(#cTop)"/>
          <path d="M52 420 L66 266 Q72 224 114 214 L126 214 L148 318 L170 214 L182 214 Q224 224 230 266 L244 420 Z" fill="url(#cBlazer)" stroke="#38bdf8" stroke-opacity="0.4" stroke-width="1.5"/>
          <path d="M126 214 L98 272 L134 328 L148 318 Z" fill="url(#cBlazerDark)"/>
          <path d="M170 214 L198 272 L162 328 L148 318 Z" fill="url(#cBlazerDark)"/>
          <circle cx="184" cy="264" r="5" fill="#fbbf24"/>
          <path d="M128 216 Q148 244 168 216" fill="none" stroke="#fbbf24" stroke-width="2"/>
          <path d="M68 258 Q46 322 58 412 L90 412 Q84 334 98 274 Z" fill="url(#cBlazerDark)"/>
          <g id="edu-arm" style="transform-origin: 204px 256px;">
            <path d="M204 252 Q242 238 264 196 L278 206 Q256 260 210 280 Z" fill="url(#cBlazer)"/>
            <line x1="270" y1="196" x2="294" y2="144" stroke="#fbbf24" stroke-width="2.6" stroke-linecap="round"/>
            <circle cx="294" cy="144" r="3.6" fill="#38bdf8"/>
            <ellipse cx="270" cy="197" rx="10" ry="8.5" fill="url(#cSkin)"/>
          </g>
          <path d="M132 182 L164 182 L168 220 Q148 232 128 220 Z" fill="url(#cSkin)"/>
          <g id="edu-head" style="transform-origin: 148px 186px;">
            <circle cx="101" cy="146" r="4" fill="#fbbf24"/>
            <circle cx="195" cy="146" r="4" fill="#fbbf24"/>
            <path d="M103 128 Q103 74 148 72 Q193 74 193 128 Q193 180 148 190 Q103 180 103 128 Z" fill="url(#cSkin)"/>
            <ellipse cx="120" cy="148" rx="10" ry="5.5" fill="#e11d48" opacity="0.14"/>
            <ellipse cx="176" cy="148" rx="10" ry="5.5" fill="#e11d48" opacity="0.14"/>
            <path d="M98 128 Q94 64 148 62 Q202 64 198 128 Q192 92 158 84 Q122 86 98 128 Z" fill="url(#cHair)"/>
            <circle cx="148" cy="112" r="2.6" fill="#be123c"/>
            <path d="M117 114 Q129 107 140 112 M156 112 Q167 107 179 114" fill="none" stroke="#1c1917" stroke-width="3" stroke-linecap="round"/>
            <g id="edu-eyes" style="transform-origin: 148px 124px;">
              <ellipse cx="128" cy="124" rx="7.5" ry="5.5" fill="#fff"/>
              <circle cx="129" cy="124" r="3.8" fill="#1c1917"/>
              <circle cx="130.5" cy="122.4" r="1.3" fill="#fff"/>
              <ellipse cx="168" cy="124" rx="7.5" ry="5.5" fill="#fff"/>
              <circle cx="167" cy="124" r="3.8" fill="#1c1917"/>
              <circle cx="168.5" cy="122.4" r="1.3" fill="#fff"/>
            </g>
            <path d="M148 126 Q146 138 143 142 Q148 146 153 142" fill="none" stroke="#ad6d48" stroke-width="2" stroke-linecap="round"/>
            <path id="edu-smile" d="M134 157 Q148 168 162 157" fill="none" stroke="#9f1239" stroke-width="3" stroke-linecap="round"/>
            <ellipse id="edu-mouth" cx="148" cy="160" rx="8" ry="1.2" fill="#881337" opacity="0"/>
          </g>
        </g>
      </svg>
    `;
  }

  function createClaudeStudio3D(canvasSelector) {
    const canvas = document.querySelector(canvasSelector);
    const W = 1280, H = 720;
    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
    renderer.setPixelRatio(1);
    renderer.setSize(W, H, false);
    renderer.setClearColor(0x000000, 0);

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 200);
    camera.position.set(0, 1.2, 14.5);
    camera.lookAt(0, 0.3, 0);

    // Subtle orbital tech rings behind content
    const ringA = new THREE.Mesh(
      new THREE.TorusGeometry(4.2, 0.035, 10, 88),
      new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.28 })
    );
    ringA.position.set(2.2, 0.4, -4.5);
    ringA.rotation.x = Math.PI / 2.6;
    const ringB = new THREE.Mesh(
      new THREE.TorusGeometry(5.6, 0.025, 10, 88),
      new THREE.MeshBasicMaterial({ color: 0xfbbf24, transparent: true, opacity: 0.22 })
    );
    ringB.position.set(2.2, 0.4, -5.2);
    ringB.rotation.y = Math.PI / 3.4;
    scene.add(ringA, ringB);

    // Deterministic luminous floating particles
    const pGeo = new THREE.SphereGeometry(0.05, 8, 8);
    const pCyan = new THREE.MeshBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.48 });
    const pGold = new THREE.MeshBasicMaterial({ color: 0xfbbf24, transparent: true, opacity: 0.45 });
    const particles = [];
    for (let i = 0; i < 40; i++) {
      const m = new THREE.Mesh(pGeo, i % 3 === 0 ? pGold : pCyan);
      const bx = Math.sin(i * 1.91) * 11.5;
      const by = Math.cos(i * 2.13) * 4.4 + 0.5;
      const bz = Math.sin(i * 0.87) * 6.0 - 3.5;
      m.position.set(bx, by, bz);
      scene.add(m);
      particles.push({ mesh: m, bx, by, bz, idx: i });
    }

    function renderAt(t) {
      ringA.rotation.z = t * 0.28;
      ringB.rotation.z = -t * 0.22;
      for (const p of particles) {
        p.mesh.position.y = p.by + Math.sin(t * 0.85 + p.idx * 0.6) * 0.34;
        p.mesh.position.x = p.bx + Math.cos(t * 0.45 + p.idx * 0.7) * 0.22;
      }
      renderer.render(scene, camera);
    }
    renderAt(0);
    return { renderAt };
  }

  function animateEducator(t, isSpeaking) {
    const eyes = document.getElementById("edu-eyes");
    if (eyes) {
      const blink = t % 3.8;
      const sy = (blink > 3.58 && blink < 3.74) ? 0.12 : 1.0;
      eyes.setAttribute("transform", `translate(0, ${124 * (1 - sy)}) scale(1, ${sy})`);
    }
    const mouth = document.getElementById("edu-mouth");
    const smile = document.getElementById("edu-smile");
    if (mouth && smile) {
      if (isSpeaking) {
        mouth.setAttribute("ry", (1.6 + Math.abs(Math.sin(t * 11.5)) * 4.2).toFixed(2));
        mouth.setAttribute("opacity", "0.88");
        smile.setAttribute("opacity", "0.22");
      } else {
        mouth.setAttribute("opacity", "0");
        smile.setAttribute("opacity", "1");
      }
    }
  }

  global.ClaudeStudio = { mountEducator, createClaudeStudio3D, animateEducator };
})(window);
