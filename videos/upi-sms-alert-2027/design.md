# Design System — UPI SMS Alert Short
- Canvas: 1080×1920 portrait, 30fps; 79.03s provisional timeline.
- Style: bold 2.5D editorial explainer, original layered SVG illustration and UI metaphors.
- Palette: deep navy #0B1026; yellow #FFD43B; red #FF4D5E; green #2EE59D; white #FFFFFF.
- Hindi type: Noto Sans Devanagari; render environment must install fonts-noto-core (no font file is currently bundled in repo). Numerals: monospace/tabular.
- Safe area: 72px horizontal, 120px top/bottom. Headline 72–104px; support 36–44px.
- Depth stack: BG radial navy/grid; MID SVG hero; FG parallax rings/chips/particles; TYPE in its own safe zone.
- New shot every 2.13s with 2.35s scene span and 0.22s overlap. Deterministic finite GSAP only; no Math.random, Date.now or infinite loops.
- No photoreal people, copied bank logos, external stock imagery or fake official interfaces.
- All timing provisional pending the user's recording.
