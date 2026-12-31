# Storyboard — Howrah Bridge 3D Documentary

**Format:** 9:16, 30 fps, target 720×1280, 11 visual blocks of approximately 10 seconds each.  
**Timing rule:** voice is authoritative. Use the actual MP3 duration and word timestamps; trim/extend visuals, never stretch speech or insert dead air. A 10-second block is a production unit, not a hard speech slot.

| Block | Visual direction (true 3D) | Camera / motion | On-screen words | Sound / transition |
|---|---|---|---|---|
| 01 | Photorealistic 3D establishing recreation of Howrah Bridge above the Hooghly at blue-hour dawn; river traffic and humid Kolkata haze. | Slow aerial crane-in, subtle parallax in river and mist. | “हावड़ा ब्रिज” → “1943 से” | Deep cinematic low hit, river ambience; match-cut into truss. |
| 02 | Full cantilever bridge structure; highlight 78 hanger assemblies, 39 on each side with restrained technical callouts. | Camera tracks along bridge axis; hanger markers illuminate sequentially. | “78 STEEL HANGERS” / “39 + 39” | Metallic pass-by; line-draw transition. |
| 03 | Close 3D macro of a hanger base, cross-girder joint and protective steel hood; show water path being blocked. | Macro dolly with shallow depth of field; slow 20-degree orbit. | “PROTECTIVE STEEL HOOD” | Low metal resonance; wipe following the hood edge. |
| 04 | Historically framed reenactment: red paan/gutkha-stained deposits on a protective hood, moisture and surface corrosion developing over time. Do not show a real person spitting. | Controlled macro push-in; corrosion appears as a time-lapse material change. | “2011 REPORTS” / “CORROSION” | Subtle gritty texture; cut on corrosion spread. |
| 05 | Split-screen physical 3D steel-cover cross-section comparing 6 mm and approximately 3 mm. Clear “historical reported measurement” qualifier. | Camera slides across a calibrated measuring gauge; thickness bars animate. | “6 mm → ~3 mm” / “HISTORICAL REPORT” | Two restrained metal ticks; hard cut. |
| 06 | Protective cover upgrade: old hood transitions to washable fibreglass cover; maintenance worker cleans the surface, no logos. | Side dolly and close-up wipe test; gentle crane-out. | “FIBREGLASS PROTECTION” / “MAINTENANCE” | Water rinse ambience; soft dissolve. |
| 07 | Technical fact-check: isolate the protective hood from the full bridge structure; show the intact bridge silhouette and label the scope of the historical report. | Camera pulls back from hood to whole bridge; stable geometry. | “HOOD DAMAGE ≠ BRIDGE COLLAPSE” | Music drops briefly for clarity; clean cut. |
| 08 | 3D educational explainer of gutkha components as neutral labelled forms: tobacco, areca nut/supari, lime; no package or brand. | Objects separate in a controlled exploded-view orbit. | “तंबाकू” / “सुपारी” / “स्वास्थ्य जोखिम” | Soft whooshes, restrained; transition through a circular mask. |
| 09 | Non-graphic medical 3D illustration of cheek lining and oral submucous fibrosis: tissue gradually stiffens, mouth opening range reduces. Anatomically respectful, not horror imagery. | Slow medical-camera push, simple cross-section animation. | “ORAL SUBMUCOUS FIBROSIS” / “मुंह खुलना मुश्किल” | Soft heartbeat-like low pulse; fade to neutral. |
| 10 | Clean public-health end card integrated into a 3D clinic/help environment; quitline number large and readable. | Slow dolly toward a phone/help desk; text stays stable. | “1800-112-356” / “National Tobacco Quitline” | Calm hopeful music lift; light sweep. |
| 11 | Return to the bridge at sunrise; people cross responsibly, clean walkway, river glints. | Aerial pull-back with natural atmospheric motion. | “गुटखा छोड़िए” / “सार्वजनिक जगह पर मत थूकिए” | Resolve music, final soft impact, clean end. |

## Rendering requirements
- Each block must be an actual animated 3D scene or 3D-rendered footage, not a still with a zoom filter.
- Bridge geometry, hanger spacing, hood cross-section, thickness comparison and fibreglass replacement are distinct 3D assets.
- Camera movement must be continuous and physically plausible; no frozen frames, jitter, flicker or warped structural lines.
- Keep captions in HyperFrames/GSAP overlays, never baked into generated/3D footage. Preserve Hindi matras and word-level timing.
- If 10 seconds is not enough for the narration in a block, allocate the measured duration; do not speed up voice.
