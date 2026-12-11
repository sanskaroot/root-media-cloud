(function (root) {
  "use strict";

  function bounded(value, fallback, min, max) {
    const n = Number(value);
    return Number.isFinite(n) ? Math.min(max, Math.max(min, n)) : fallback;
  }

  function addHindiSafeTextReveal(timeline, target, options) {
    const o = options || {};
    const duration = bounded(o.duration, 0.7, 0.05, 4);
    // Animate the complete text node. Never split Devanagari grapheme clusters.
    timeline.fromTo(target,
      { autoAlpha: 0, y: bounded(o.offsetY, 18, -120, 120) },
      { autoAlpha: 1, y: 0, duration, ease: o.ease || "power2.out" },
      bounded(o.at, 0, 0, 30)
    );
    return timeline;
  }

  function addStaggerEntrance(timeline, targets, options) {
    const o = options || {};
    const items = Array.from(targets || []);
    if (new Set(items).size !== items.length) throw new Error("stagger targets must be unique");
    const start = bounded(o.at, 0, 0, 30);
    const stagger = bounded(o.stagger, 0.12, 0, 0.5);
    const duration = bounded(o.duration, 0.55, 0.05, 3);
    items.forEach((target, index) => {
      timeline.fromTo(target,
        { autoAlpha: 0, y: bounded(o.offsetY, 24, -120, 120) },
        { autoAlpha: 1, y: 0, duration, ease: o.ease || "power2.out" },
        start + index * stagger
      );
    });
    return timeline;
  }

  function addCameraMove(timeline, wrapperSelector, outerSelector, options) {
    if (!wrapperSelector || wrapperSelector === outerSelector) {
      throw new Error("camera motion must target a nested camera wrapper, not the outer SVG/root");
    }
    const o = options || {};
    timeline.to(wrapperSelector, {
      x: bounded(o.x, 0, -640, 640),
      y: bounded(o.y, 0, -360, 360),
      scale: bounded(o.scale, 1, 0.5, 2),
      duration: bounded(o.duration, 1.5, 0.05, 8),
      ease: o.ease || "sine.inOut"
    }, bounded(o.at, 0, 0, 30));
    return timeline;
  }

  function addSceneTransition(timeline, target, options) {
    const o = options || {};
    const type = o.type || "fade";
    if (type !== "fade" && type !== "slide") throw new Error("transition type must be fade or slide");
    const duration = bounded(o.duration, 0.65, 0.05, 3);
    const from = type === "slide"
      ? { autoAlpha: 0, x: bounded(o.distance, 80, -240, 240) }
      : { autoAlpha: 0 };
    const to = type === "slide"
      ? { autoAlpha: 1, x: 0, duration, ease: o.ease || "power2.out" }
      : { autoAlpha: 1, duration, ease: o.ease || "power2.out" };
    timeline.fromTo(target, from, to, bounded(o.at, 0, 0, 30));
    return timeline;
  }

  function applyReducedMotion(timeline, shouldReduce) {
    if (shouldReduce) {
      timeline.progress(1).pause();
      return "static-final-frame";
    }
    return "motion-enabled";
  }

  root.RootMotion = Object.freeze({
    addHindiSafeTextReveal,
    addStaggerEntrance,
    addCameraMove,
    addSceneTransition,
    applyReducedMotion
  });
})(typeof window !== "undefined" ? window : globalThis);
