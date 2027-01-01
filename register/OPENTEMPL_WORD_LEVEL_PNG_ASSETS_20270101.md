# OpenTempl Word-Level PNG Asset Pipeline — 2027-01-01

## REGISTER FIRST — approved scope

- Episode: Howrah Bridge + Gutkha (existing locked episode; 11 scenes / 29 shots; 107.448s mastered narration).
- Design tool: user's fork `sanskaroot/opentempl` (public; default branch `main`), upstream `noah-thing/opentempl`.
- Deliverable: one separately named transparent PNG per distinct spoken/script word occurrence where required by the storyboard; preserve repeated words as separate timed instances or reuse one identical master with an occurrence manifest. Do not silently collapse repeated words where emphasis/style differs.
- Canvas target: 1080x1920 vertical. Balanced + Hybrid visual language. Export alpha PNG where useful; also preserve editable OpenTempl/SVG source and a manifest.
- Downstream: Blender remains final scene renderer. PNGs are graphic overlays/assets only; no slideshow substitution and no replacement of Blender.
- Reuse existing approved `suraj_maya2` mastered audio and locked script. No TTS/music regeneration.
- Cost boundary: use the existing fork and local/free workflows; no paid API, new credentials, cloud GPU, or unexpected billing.
- Register-first gate: this plan is recorded before any asset generation or code/runtime integration.

## Implementation sequence

1. Inspect `sanskaroot/opentempl` README, supported import/export formats, local runtime and licensing. Do not assume it has a working MCP or bulk word-export endpoint until verified.
2. Locate and read the canonical Howrah Bridge + Gutkha script/manifest in Root Media Cloud. Extract the exact Hindi/English word sequence and scene/shot/time associations; do not reconstruct from memory.
3. Produce a word inventory CSV/JSON with stable IDs, exact Unicode text, occurrence index, scene/shot, timing, visual treatment, source and reuse key. Preserve punctuation and Devanagari grapheme correctness.
4. Create one design system and 3-shot visual pilot first; check readability, transparent edges, clipping, spelling, consistent type, colour and safe margins.
5. After pilot QC, batch-export every approved word PNG, editable source, contact sheet and manifest. Reuse identical approved masters when exact text + treatment match.
6. Validate file count against inventory, dimensions 1080x1920, alpha, hashes, non-zero size, PNG decode and missing/duplicate IDs. Commit assets/manifests; package final deliverables in GitHub Release, not Actions artifacts.
7. Integrate PNGs into Blender shots only after QC; preserve the existing audio and 11-scene/29-shot plan.

## Status

- IMPLEMENTED: scope and guarded production plan registered.
- INTEGRATED: OpenTempl runtime/MCP/bulk-export integration not yet verified or implemented.
- REUSED: existing episode plan, audio and visual direction designated for reuse.
- TEST EVIDENCE: GitHub repository inventory confirms `sanskaroot/opentempl`, public, default branch `main`; no clone/build/export test has run.
- SECURITY & EXECUTION-BOUNDARY: no model downloads, API keys, paid service, cloud GPU, install, runtime launch, render, Release overwrite or YouTube upload.
- BLOCKERS: canonical full script/word manifest still needs to be located and read; OpenTempl export/runtime capabilities need verification; user-facing PNG generation has not started.
- STATUS: REGISTERED / implementation NOT STARTED.
