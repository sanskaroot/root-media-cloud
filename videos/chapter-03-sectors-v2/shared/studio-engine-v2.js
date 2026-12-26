/* Chapter 3 v2 — Nature-Inspired Three.js Engine + Expressive Indian Educator */
(function (global) {
  function mountNatureHills(selector) {
    const el = document.querySelector(selector);
    if (!el) return;
    el.innerHTML = `
      <svg viewBox="0 0 1280 200" width="100%" height="100%" preserveAspectRatio="none" aria-hidden="true">
        <path d="M0,120 Q210,35 460,95 T960,72 T1280,105 L1280,200 L0,200 Z" fill="#b7e4c7" fill-opacity="0.52"/>
        <path d="M0,148 Q260,82 540,132 T1060,98 T1280,138 L1280,200 L0,200 Z" fill="#74c69d" fill-opacity="0.38"/>
        <path d="M0,174 Q320,130 680,165 T1280,145 L1280,200 L0,200 Z" fill="#40916c" fill-opacity="0.22"/>
      </svg>
    `;
  }

  function mountEducatorV2(containerSelector) {
    const el = document.querySelector(containerSelector);
    if (!el) return;
    el.innerHTML = `
      <svg viewBox="0 0 300 420" width="100%" height="100%" aria-label="Indian Female Educator Teaching">
        <defs>
          <linearGradient id="v2Blazer" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#0f766e"/>
            <stop offset="55%" stop-color="#115e59"/>
            <stop offset="100%" stop-color="#064e3b"/>
          </linearGradient>
          <linearGradient id="v2BlazerDark" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#134e4a"/>
            <stop offset="100%" stop-color="#042f2e"/>
          </linearGradient>
          <linearGradient id="v2Top" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#fffbeb"/>
            <stop offset="100%" stop-color="#fef3c7"/>
          </linearGradient>
          <linearGradient id="v2Skin" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#e3a882"/>
            <stop offset="100%" stop-color="#c98862"/>
          </linearGradient>
          <linearGradient id="v2SkinShadow" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#c6835c"/>
            <stop offset="100%" stop-color="#ad6d48"/>
          </linearGradient>
          <linearGradient id="v2Hair" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#292524"/>
            <stop offset="60%" stop-color="#1c1917"/>
            <stop offset="100%" stop-color="#0c0a09"/>
          </linearGradient>
        </defs>

        <g id="edu-body">
          <!-- Flowing back hair -->
          <path d="M84 96 Q62 162 72 246 Q100 264 150 262 Q200 264 224 246 Q234 162 212 96 Z" fill="url(#v2Hair)"/>

          <!-- Soft shoulder shadow -->
          <ellipse cx="148" cy="240" rx="74" ry="20" fill="rgba(4,47,46,0.12)"/>

          <!-- Tailored Ivory Inner Blouse -->
          <path d="M116 216 L180 216 L188 335 L108 335 Z" fill="url(#v2Top)"/>

          <!-- Tailored Teal-Emerald Blazer Body -->
          <path d="M52 420 L66 266 Q72 224 114 214 L126 214 L148 318 L170 214 L182 214 Q224 224 230 266 L244 420 Z" fill="url(#v2Blazer)" stroke="#a7f3d0" stroke-opacity="0.4" stroke-width="1.5"/>

          <!-- Blazer Lapels -->
          <path d="M126 214 L98 272 L134 328 L148 318 Z" fill="url(#v2BlazerDark)"/>
          <path d="M170 214 L198 272 L162 328 L148 318 Z" fill="url(#v2BlazerDark)"/>

          <!-- Subtle Gold Leaf Brooch -->
          <g transform="translate(182, 266)">
            <path d="M0,0 C6,-10 14,-8 12,2 C10,10 2,10 0,0 Z" fill="#f59e0b" stroke="#fef08a" stroke-width="0.9"/>
            <line x1="2" y1="0" x2="9" y2="-2" stroke="#fef08a" stroke-width="0.9"/>
          </g>

          <!-- Delicate Gold Necklace -->
          <path d="M128 216 Q148 244 168 216" fill="none" stroke="#f59e0b" stroke-width="2" stroke-linecap="round"/>
          <circle cx="148" cy="233" r="3" fill="#fbbf24"/>

          <!-- Left Arm (gentle relaxed curve) -->
          <path d="M68 258 Q46 322 58 412 L90 412 Q84 334 98 274 Z" fill="url(#v2BlazerDark)"/>

          <!-- Right Arm (expressive teaching gesture + slender pointer) -->
          <g id="edu-arm" style="transform-origin: 204px 256px;">
            <path d="M204 252 Q242 238 264 196 L278 206 Q256 260 210 280 Z" fill="url(#v2Blazer)"/>
            <!-- Cuff -->
            <path d="M261 199 L276 208" stroke="#fef3c7" stroke-width="4" stroke-linecap="round"/>
            <!-- Slender Gold Teaching Pointer -->
            <line x1="270" y1="196" x2="294" y2="144" stroke="#b45309" stroke-width="2.6" stroke-linecap="round"/>
            <circle cx="294" cy="144" r="3.4" fill="#fbbf24"/>
            <!-- Graceful Hand -->
            <ellipse cx="270" cy="197" rx="10" ry="8.5" fill="url(#v2Skin)"/>
            <path d="M269 191 Q274 180 278 188" fill="none" stroke="#c98862" stroke-width="3" stroke-linecap="round"/>
          </g>

          <!-- Neck -->
          <path d="M132 182 L164 182 L168 220 Q148 232 128 220 Z" fill="url(#v2Skin)"/>
          <path d="M132 182 Q148 196 164 182 L164 194 Q148 204 132 194 Z" fill="url(#v2SkinShadow)" opacity="0.45"/>

          <!-- Head Group -->
          <g id="edu-head" style="transform-origin: 148px 186px;">
            <!-- Gold Jhumka Earrings -->
            <circle cx="101" cy="146" r="4" fill="#fbbf24"/>
            <path d="M97 151 L105 151 L107 159 Q101 163 95 159 Z" fill="#f59e0b"/>
            <circle cx="195" cy="146" r="4" fill="#fbbf24"/>
            <path d="M191 151 L199 151 L201 159 Q195 163 189 159 Z" fill="#f59e0b"/>

            <!-- Face Contour -->
            <path d="M103 128 Q103 74 148 72 Q193 74 193 128 Q193 180 148 190 Q103 180 103 128 Z" fill="url(#v2Skin)"/>

            <!-- Warm Blush -->
            <ellipse cx="120" cy="148" rx="10" ry="5.5" fill="#e11d48" opacity="0.14"/>
            <ellipse cx="176" cy="148" rx="10" ry="5.5" fill="#e11d48" opacity="0.14"/>

            <!-- Soft Glossy Hair Sweep -->
            <path d="M98 128 Q94 64 148 62 Q202 64 198 128 Q192 92 158 84 Q122 86 98 128 Z" fill="url(#v2Hair)"/>
            <path d="M118 76 Q148 68 176 80" fill="none" stroke="#57534e" stroke-width="2" stroke-linecap="round" opacity="0.55"/>

            <!-- Small Elegant Bindi -->
            <circle cx="148" cy="112" r="2.8" fill="#be123c"/>

            <!-- Expressive Eyebrows -->
            <path id="edu-brows" d="M117 114 Q129 107 140 112 M156 112 Q167 107 179 114" fill="none" stroke="#1c1917" stroke-width="3" stroke-linecap="round"/>

            <!-- Eyes (with Blink Group) -->
            <g id="edu-eyes" style="transform-origin: 148px 124px;">
              <ellipse cx="128" cy="124" rx="7.5" ry="5.5" fill="#ffffff"/>
              <circle cx="129" cy="124" r="3.8" fill="#1c1917"/>
              <circle cx="130.5" cy="122.4" r="1.3" fill="#ffffff"/>

              <ellipse cx="168" cy="124" rx="7.5" ry="5.5" fill="#ffffff"/>
              <circle cx="167" cy="124" r="3.8" fill="#1c1917"/>
              <circle cx="168.5" cy="122.4" r="1.3" fill="#ffffff"/>

              <!-- Soft Eyeliner Arc -->
              <path d="M120 123 Q128 117 136 123" fill="none" stroke="#1c1917" stroke-width="1.8" stroke-linecap="round"/>
              <path d="M160 123 Q168 117 176 123" fill="none" stroke="#1c1917" stroke-width="1.8" stroke-linecap="round"/>
            </g>

            <!-- Delicate Nose -->
            <path d="M148 126 Q146 138 143 142 Q148 146 153 142" fill="none" stroke="#ad6d48" stroke-width="2" stroke-linecap="round"/>

            <!-- Warm Smile / Animated Speaking Mouth -->
            <path id="edu-smile" d="M134 157 Q148 168 162 157" fill="none" stroke="#9f1239" stroke-width="3" stroke-linecap="round"/>
            <ellipse id="edu-mouth" cx="148" cy="160" rx="8" ry="1.2" fill="#881337" opacity="0"/>
          </g>
        </g>
      </svg>
    `;
  }

  function createNatureStudio3D(canvasSelector) {
    const canvas = document.querySelector(canvasSelector);
    const W = 1280, H = 720;
    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
    renderer.setPixelRatio(1);
    renderer.setSize(W, H, false);
    renderer.setClearColor(0x000000, 0);

    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(42, W / H, 0.1, 200);
    camera.position.set(0, 1.8, 14);
    camera.lookAt(0, 0.5, 0);

    scene.add(new THREE.HemisphereLight(0xfffbeb, 0x6ee7b7, 1.6));
    const sunLight = new THREE.DirectionalLight(0xfef08a, 1.4);
    sunLight.position.set(10, 12, 8);
    scene.add(sunLight);

    // Deterministic floating stylized leaves (fresh nature vibe)
    const leafShape = new THREE.Shape();
    leafShape.moveTo(0, 0);
    leafShape.quadraticCurveTo(0.28, 0.25, 0, 0.65);
    leafShape.quadraticCurveTo(-0.28, 0.25, 0, 0);
    const leafGeo = new THREE.ShapeGeometry(leafShape);

    const leafPalette = [0x10b981, 0x34d399, 0x059669, 0x6ee7b7, 0x84cc16];
    const leaves = [];
    for (let i = 0; i < 18; i++) {
      const mat = new THREE.MeshBasicMaterial({
        color: leafPalette[i % leafPalette.length],
        transparent: true,
        opacity: 0.42 + (i % 3) * 0.12,
        side: THREE.DoubleSide
      });
      const mesh = new THREE.Mesh(leafGeo, mat);
      const bx = Math.sin(i * 2.13) * 10.5;
      const by = Math.cos(i * 1.47) * 4.5 + 1.0;
      const bz = Math.sin(i * 0.89) * 5.0 - 2.5;
      const sc = 0.65 + (i % 4) * 0.22;
      mesh.scale.set(sc, sc, sc);
      mesh.position.set(bx, by, bz);
      scene.add(mesh);
      leaves.push({ mesh, bx, by, bz, idx: i });
    }

    // Soft sunlit golden pollen motes
    const moteGeo = new THREE.SphereGeometry(0.055, 8, 8);
    const moteMat = new THREE.MeshBasicMaterial({ color: 0xfde047, transparent: true, opacity: 0.5 });
    const motes = [];
    for (let i = 0; i < 24; i++) {
      const m = new THREE.Mesh(moteGeo, moteMat);
      const bx = Math.cos(i * 1.91) * 11.2;
      const by = Math.sin(i * 2.37) * 4.2 + 0.8;
      const bz = Math.cos(i * 0.77) * 6.0 - 3.0;
      m.position.set(bx, by, bz);
      scene.add(m);
      motes.push({ mesh: m, bx, by, bz, idx: i });
    }

    function renderAt(t) {
      // Gentle breeze motion
      for (const l of leaves) {
        l.mesh.position.x = l.bx + Math.sin(t * 0.55 + l.idx * 0.9) * 0.65;
        l.mesh.position.y = l.by + Math.cos(t * 0.42 + l.idx * 1.1) * 0.45;
        l.mesh.rotation.z = Math.sin(t * 0.8 + l.idx) * 0.75 + l.idx * 0.4;
        l.mesh.rotation.y = t * 0.35 + l.idx * 0.6;
      }
      for (const m of motes) {
        m.mesh.position.y = m.by + Math.sin(t * 0.9 + m.idx * 0.5) * 0.32;
        m.mesh.position.x = m.bx + Math.cos(t * 0.45 + m.idx * 0.8) * 0.25;
      }
      renderer.render(scene, camera);
    }

    renderAt(0);
    return { scene, camera, renderer, renderAt };
  }

  function animateEducatorDeterministically(t, isSpeaking) {
    const eyes = document.getElementById("edu-eyes");
    if (eyes) {
      // Blink smoothly every ~3.8 seconds
      const blinkCycle = t % 3.8;
      const scaleY = (blinkCycle > 3.58 && blinkCycle < 3.74) ? 0.12 : 1.0;
      eyes.setAttribute("transform", `translate(0, ${124 * (1 - scaleY)}) scale(1, ${scaleY})`);
    }
    const mouth = document.getElementById("edu-mouth");
    const smile = document.getElementById("edu-smile");
    if (mouth && smile) {
      if (isSpeaking) {
        const open = 1.6 + Math.abs(Math.sin(t * 11.5)) * 4.4;
        mouth.setAttribute("ry", open.toFixed(2));
        mouth.setAttribute("opacity", "0.88");
        smile.setAttribute("opacity", "0.25");
      } else {
        mouth.setAttribute("opacity", "0");
        smile.setAttribute("opacity", "1");
      }
    }
  }

  global.StudioV2 = {
    mountNatureHills,
    mountEducatorV2,
    createNatureStudio3D,
    animateEducatorDeterministically
  };
})(window);
