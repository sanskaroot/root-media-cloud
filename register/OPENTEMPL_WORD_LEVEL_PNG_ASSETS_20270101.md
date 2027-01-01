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


## Implementation readback — 2027-01-01

- Canonical script located and read: `videos/howrah-bridge-gutkha-3d/voice-script.txt`; source blob SHA `a576cfc3927af2f10ad006774e8405d438e60bbb`.
- Canonical storyboard read: `videos/howrah-bridge-gutkha-3d/storyboard.md`; 11 blocks and exact on-screen phrase guidance confirmed.
- Exact inventory prepared from the canonical voice script: **245 whitespace-delimited word occurrences across 11 scene lines**. Punctuation remains attached to the source token; no paraphrasing or invented words.
- Inventory committed at `videos/howrah-bridge-gutkha-3d/word-png-inventory.json`; commit `4d06a33a0420af5058b4b1f086fa174fdeb9c21b`. Each entry has a stable ID, scene ID, exact source text, pending timing flag and target PNG path.
- OpenTempl fork README verified: transparent PNG/SVG export, local/offline editor, MIT code licence, and upstream MCP endpoint documented. No OpenTempl MCP tool/connection is exposed in this ChatGPT session; the fork's own runtime/deployment and bulk export have not been verified.
- No PNG has been generated yet. No user asset is represented as completed. Word-level timestamps are also pending; inventory currently maps words to scene lines only.
- **IMPLEMENTED:** canonical word inventory and design/export scope.
- **INTEGRATED:** not yet; OpenTempl runtime/MCP adapter unavailable in this session.
- **REUSED:** canonical 11-scene script/storyboard; no TTS or music regenerated.
- **TEST EVIDENCE:** script readback; inventory count 245 / 11 scene lines; inventory commit SHA above. OpenTempl README readback only; no editor/export test.
- **SECURITY & EXECUTION-BOUNDARY:** no API key, paid service, cloud generation, install, deployment or external publishing.
- **BLOCKERS:** connect/run the user's `sanskaroot/opentempl` fork (or provide its reachable editor/MCP endpoint); render and QC all 245 PNGs; obtain word timestamps separately for precise Blender sync. Word timestamps are required for precise Blender sync, but not for PNG export.
- **STATUS:** PARTIAL — register and inventory GREEN; PNG generation BLOCKED pending OpenTempl runtime connection.


### User correction — repository-only image production boundary — 2027-01-01

- **Explicit user instruction:** do not generate or display any images inside ChatGPT. All image-generation/design/export work must happen inside the user's GitHub repositories and be committed there. This is a hard boundary for this task.
- **Corrected deliverable:** 245 separate, individually named transparent PNG word assets under `assets/opentempl/gutkha/words/`, based on the existing canonical inventory. Do not substitute a composite poster, contact sheet, mockup, placeholder PNG, or text-only SVG and claim it is the requested painted asset.
- **OpenTempl capability evidence:** the fork README describes its Generate feature as using the user's own OpenAI or OpenRouter key; without a key, it only writes a prompt for the user to take elsewhere and bring an image back. The README also documents an MCP endpoint at `https://opentempl.org/api/mcp`, but that is the upstream hosted endpoint, not verified as a deployment of `sanskaroot/opentempl`. No OpenTempl connector/tool is exposed in this ChatGPT session.
- **Execution boundary:** no OpenAI/OpenRouter key is present or authorized, no hosted fork URL/MCP endpoint has been supplied or verified, and GitHub repository tools can commit bytes/code but cannot themselves perform generative painting. Do not add credentials, switch to another image service, call ChatGPT image generation, or claim a PNG was generated.
- **Next required integration:** connect the user's deployed `sanskaroot/opentempl` instance/MCP endpoint to the repository-side production workflow, or explicitly authorize and configure the existing OpenTempl Generate integration with a user-owned key. Once connected, generate a 3-word pilot inside that workflow, inspect exported PNGs, then batch the 245 inventory entries.
- **IMPLEMENTED:** corrected hard boundary and documented verified OpenTempl Generate/key behavior.
- **INTEGRATED:** no image-generation runtime or repo-side export worker connected.
- **REUSED:** existing 245-entry inventory and canonical script; no regenerated audio.
- **TEST EVIDENCE:** readback of `sanskaroot/opentempl/README.md` and `package.json`; README explicitly says Generate uses own OpenAI/OpenRouter key and exports PNG/SVG. No image render/export test executed.
- **SECURITY & EXECUTION-BOUNDARY:** no image generated in chat; no credentials read or added; no paid API, billing, external image provider, or placeholder assets.
- **BLOCKERS:** verified reachable deployment/MCP endpoint for the user's fork or user-authorized OpenTempl AI key and repo-side workflow integration.
- **STATUS:** PARTIAL — inventory GREEN; image production BLOCKED until the user's OpenTempl runtime is connected.


### OpenTempl endpoint recovered from the user's fork — 2027-01-01

- **Correction to prior blocker:** the user was right; the MCP endpoint was already documented inside `sanskaroot/opentempl`. Do not ask the user to provide it again.
- `README.md` documents the Streamable HTTP MCP endpoint as `https://opentempl.org/api/mcp`.
- `api/mcp.ts` independently confirms the same endpoint in its source comment and implements POST-based stateless MCP transport, with OPTIONS preflight and GET behavior documented in code.
- `vercel.json` configures `api/mcp.ts` as a Vercel function with 120-second max duration. This establishes intended deployment configuration, not proof that the live domain currently serves this exact fork revision.
- **Next technical gate:** connect to the documented endpoint and perform MCP initialize + tools/list; verify server identity/capabilities and discover design/create/edit/preview/export tools. Then run a no-cost 3-word pilot using the existing inventory. Do not generate anything in ChatGPT or use another provider.
- A web open attempt could not retrieve the endpoint; live HTTP/MCP handshake remains unverified in this session. No credentials or secrets were requested or read.
- **IMPLEMENTED:** recovered endpoint from repository source/docs; corrected the inaccurate prior statement that the user needed to provide it.
- **INTEGRATED:** MCP client connection not yet established.
- **REUSED:** existing 245-word inventory, OpenTempl fork and repo-defined MCP endpoint.
- **TEST EVIDENCE:** readback of `README.md`, `api/mcp.ts`, and `vercel.json`; endpoint documented/configured. Live initialize/tools/list not yet tested.
- **SECURITY & EXECUTION-BOUNDARY:** no image generated in chat; no key/secret accessed; no paid service or new billing.
- **BLOCKERS:** live endpoint handshake and repo-side design/export orchestration still need execution.
- **STATUS:** PARTIAL — endpoint recovered; integration/runtime verification pending.


### Repository-side OpenTempl MCP bootstrap — 2027-01-01

- **REGISTER FIRST:** proceed with a repository-owned GitHub Actions workflow that performs a read-only MCP initialize + tools/list handshake against the endpoint recovered from the user's fork source: `https://opentempl.org/api/mcp`.
- No new provider, API key, paid service, deployment, external image generation service, or chat image generation. The first run is discovery-only and must not create or modify designs.
- The workflow will print the MCP server's advertised tool names/descriptions, then stop. Only after confirming the exact design and export tool schemas will a separate generation workflow be added for the 3-word pilot and then 245 word assets.
- Manual `workflow_dispatch` is used to avoid an unapproved automatic run or surprise usage. User can trigger the read-only discovery workflow from GitHub Actions.
- **IMPLEMENTED (register):** bootstrap execution plan and strict read-only first-run boundary recorded.
- **INTEGRATED:** workflow/script implementation follows this register update.
- **SECURITY & EXECUTION-BOUNDARY:** no secrets read, no external image provider, no image generation in chat, no design mutation during discovery.
- **BLOCKER:** GitHub Actions workflow must be manually dispatched; live endpoint handshake remains unverified until its run completes.
- **STATUS:** PARTIAL — repository bootstrap authorized within existing user instruction; generation remains gated on tool discovery.


### OpenTempl MCP discovery workflow committed — 2027-01-01

- **IMPLEMENTED:** added `scripts/opentempl-mcp-discovery.mjs` and manual workflow `.github/workflows/opentempl-mcp-discovery.yml` in Root Media Cloud. The script performs MCP initialize + tools/list only and prints server identity and advertised schemas; it does not call design creation, image generation, or export tools.
- **INTEGRATED:** repository-side read-only discovery client and GitHub Actions workflow are committed. Live endpoint handshake has not yet run because this session exposes no GitHub Actions workflow-dispatch action.
- **REUSED:** endpoint recovered from `sanskaroot/opentempl` source: `https://opentempl.org/api/mcp`; existing 245-entry inventory unchanged.
- **TEST EVIDENCE:** GitHub readback verified workflow and script on `main`. Script commit: `f20542eee21c6c19a49fa339657761a14fe2743f`; workflow commit: `4c3a0d32ea44753fc456cc92921ff17b0d59173a`; bootstrap register commits: plan `e3108f0a5aea497d6f1e9cbbb53a64cc0bf31b9a`, master register `a7e30f8981c1bfcc85d206b2bab1d39c5bc9e391`.
- **SECURITY & EXECUTION-BOUNDARY:** workflow is manual-only, `contents: read`, no secrets, no API key, no paid service, no external provider, no design mutation, no image generated in ChatGPT.
- **NEXT ACTION:** manually run the read-only workflow from GitHub Actions; inspect the returned tool schemas; then implement the exact OpenTempl design/PNG export calls for a 3-word pilot. Do not claim PNG generation until actual PNG files are present and QC passes.
- **BLOCKERS:** first workflow run must complete to verify live MCP endpoint and reveal actual tool schema. This ChatGPT GitHub connector does not expose workflow dispatch.
- **STATUS:** PARTIAL — repository integration committed; actual image production awaits MCP discovery run.


### OpenTempl live MCP discovery passed — 2027-01-01

- LIVE TEST: GitHub Actions run 53106815186 completed success; https://github.com/sanskaroot/root-media-cloud/actions/runs/53106815186. Job 164451735489 passed.
- MCP initialize and tools/list succeeded at https://opentempl.org/api/mcp. Server identity: opentempl 1.0.0; protocol 2025-03-26.
- 14 tools discovered: design_guide, list_styles, list_formats, list_library, search_templates, get_template, create_design, edit_design, undo_edits, get_design, preview_design, search_photos, search_icons, search_fonts.
- Capability boundary: no explicit image-generation tool and no explicit PNG/SVG export tool appears in the advertised list. Do not assume create_design makes painterly imagery or preview is an exportable transparent PNG. Handshake proves endpoint reachability, not that the live domain serves this exact fork revision.
- REGISTER-FIRST next step: inspect design_guide, list_formats and OpenTempl source for the actual export route/API and alpha-background support. Then run a zero-cost three-word pilot only if quality and export requirements can be met. If painterly generation requires an OpenAI/OpenRouter key or another provider, stop for explicit approval; do not switch providers or incur cost.
- IMPLEMENTED: live MCP handshake and tool-schema discovery verified.
- INTEGRATED: read-only discovery workflow operational; design/export pipeline not yet integrated.
- REUSED: existing 245-entry inventory, canonical script, storyboard and endpoint.
- TEST EVIDENCE: run 53106815186, job 164451735489, success; logs confirm server identity and 14 tools.
- SECURITY & EXECUTION-BOUNDARY: no design mutation, image generation, API key/secret, paid provider or user asset change.
- BLOCKERS: verify export route and transparent PNG support; verify painterly capability without new key/provider. No PNGs generated.
- STATUS: PARTIAL — discovery GREEN; production gated on verified capability.


### ComfyUI fork word-PNG production pipeline — 2027-01-01

- USER AUTHORIZATION: use sanskaroot/ComfyUI for the Howrah Bridge + Gutkha 245-word PNG production. This supersedes OpenTempl as primary image engine; retain the canonical script, storyboard, IDs and exact inventory.
- Target: separate 1080×1920 transparent PNG per word occurrence; cinematic/painterly scene-specific imagery, not a composite poster or plain text card. Preserve exact Hindi/English tokens and matras.
- Sequence: inspect fork and runtime configuration; implement API-format workflow + batch runner and manifest validation; run 3-word pilot only against an already-authorized reachable ComfyUI runtime; verify actual PNG dimensions, alpha, IDs, inventory mapping and quality; batch 245 only after pilot passes.
- Boundary: source code is not a running inference server. No paid API, cloud GPU, new credential, external provider, guessed endpoint, chat image generation, or secret in Git/logs. Do not claim generation without actual PNG files and QC.
- STATUS: PARTIAL — fork identified; source and runtime inspection pending.


### ComfyUI pipeline implementation readback — 2027-01-01

- Added scripts/comfyui-word-png-batch.py (commit 0bd747c1d403dfe819b2e16455437b1b29e1c890). The runner sends one request per word entry to an explicitly supplied ComfyUI server, polls /history, fetches image bytes via /view and validates PNG format, exact 1080×1920 dimensions and alpha when --require-alpha is selected.
- Added videos/howrah-bridge-gutkha-3d/COMFYUI_WORD_PNG_PIPELINE.md (commit cb90b6c61b9da3f1899f7e054d02209f1777f9a3) with local pilot and scale-up instructions.
- Updated inventory to ComfyUI output paths for all 245 entries; commit b14124dc257308c0bbd832ef6a4355af724a104b.
- ComfyUI fork tree SHA 507b58302b1a4c466d64be50aca5173c88c30da6; inspected README and requirements. Repository source contains no checkpoint weights; custom_nodes tree has only two scaffold paths. A live runtime, actual model and exported API workflow are not available from GitHub source alone.
- No PNGs generated. No GPU job queued. The first run remains a 3-word pilot and must be launched on the machine where the user's ComfyUI server is already running. It must pass transparent-alpha and quality review before all 245 are generated.
- STATUS: PARTIAL — code and inventory integrated; runtime/model/workflow gate remains.


- FINAL QC hardening: runner commit 2ac35fec0da0ebb1b34f225d076f6d3d546d3257 additionally rejects fully opaque alpha channels; alpha must contain actual transparent pixels.
- Runtime check: paired Windows device DESKTOP-S7H63PU is currently OFFLINE (last seen 2026-12-30 15:53 UTC+1). No ComfyUI process/server could be checked or run. GitHub tree contains no generated files under assets/comfyui/gutkha/words/.
- Current truth: repository-side runner and 245-entry output mapping are committed; generated PNG count remains 0. Need the user's ComfyUI machine online with the chosen model and API workflow for the three-word pilot.


## Resolution change — 2027-01-01 (720p CPU-first)

- User-approved canvas change: **720×1280 portrait (9:16)**, transparent PNG; supersedes the earlier 1080×1920 target for this episode's word assets.
- Keep 245 separate word-occurrence PNGs and stable IDs; do not merge occurrences into a sheet.
- Execution target: first test GitHub-hosted CPU only; no RunPod/Comfy API/GPU endpoint, billing, paid service, external credential, or laptop/remote desktop.
- Pilot gate: 3 real PNGs, verify PNG decode, exact 720×1280, alpha transparency, non-zero file size, and visual quality before batch expansion.
- Important feasibility boundary: GitHub CPU availability does not guarantee that ComfyUI plus a diffusion checkpoint can complete premium image inference within runner limits. Do not fabricate outputs or mark the pilot successful without actual files and evidence.
- If the CPU ComfyUI inference test is too slow or fails model/runtime prerequisites, stop and report the measured blocker; do not silently substitute flat placeholder art or opaque files.
- **REGISTER FIRST complete:** this resolution and execution boundary are recorded before code/workflow changes.
- **STATUS:** REGISTERED; implementation and real image generation pending.


## 720p implementation readback — 2027-01-01

- Inventory updated to 720×1280 portrait and retains all 245 unique occurrence IDs: commit 59e14fb26a2f457b7c26b04ae927ae5a8f5f87cd.
- ComfyUI runner now defaults to width 720 / height 1280 and validates against the requested dimensions: commit 8fe015d973794d81ff1617ed49909e3189b117b4.
- Pipeline guide rewritten for the 720p CPU-first policy and three-file pilot: commit ba75bb142c108bdce34e57c17156ae522c66dbe1.
- Readback checks: {"runner_default_720":true,"runner_dynamic_check":true,"no_old_dimension_check":true,"inventory_count":245,"inventory_canvas":{"width":720,"height":1280,"orientation":"portrait","background":"transparent"},"output_entries":245}.
- **Not run / blocker:** GitHub connector exposes no Actions workflow-dispatch operation in this session; repository's runner also requires a live ComfyUI API server, a compatible API workflow JSON, and checkpoint weights. The fork source tree contains no model weights. Therefore no CPU inference was started and no PNGs have been generated; actual output remains 0/245.
- No paid endpoint, GPU billing, external credentials, or laptop execution was used.
- **STATUS:** PARTIAL — 720p implementation committed and read back; real CPU generation blocked by missing ComfyUI runtime/model/workflow and no available workflow-dispatch action.


### GitHub-hosted ComfyUI execution — workflow implementation gate — 2027-01-01

- User directed immediate execution in GitHub; no more laptop/remote-device steps and no image generation inside ChatGPT.
- Implement a repository-owned GitHub Actions CPU feasibility workflow for the existing ComfyUI pipeline, manual dispatch only, starting with exactly 3 manifest entries. It must install/run ComfyUI on the GitHub runner, acquire a declared public model only if its licence/access and checksum are verified, and use a real API-format workflow. Do not fabricate PNGs or silently claim a run succeeded.
- Hard acceptance: three actual PNGs at 720×1280, RGBA with non-opaque alpha, decoded and visually reviewed; only then permit 245. If model, alpha workflow, runner memory/time, or licence cannot be established, stop with precise evidence and leave assets untouched.
- No paid provider, GPU service, secret, external credential, or laptop. No automatic batch of 245. No Release publication until pilot passes QC.
- **REGISTER FIRST:** this execution plan is recorded before any new workflow or runtime changes.
- **STATUS:** REGISTERED; actual inference and PNG count unchanged at 0/245.


### ComfyUI GitHub CPU runtime workflow — implementation readback — 2027-01-01

- **IMPLEMENTED:** added `.github/workflows/comfyui-cpu-runtime-smoke.yml` (commit `de5f13ff8ba870a0eafe3dd26339c042e4105f41`; blob `7ec163d7c52e83ce7c7b86c171dcb97c251cf851`). It clones `sanskaroot/ComfyUI` master, installs CPU-only PyTorch + ComfyUI requirements, starts `main.py --cpu`, and probes `/system_stats`.
- **INTEGRATED:** workflow is configured for manual dispatch and a narrow push trigger on changes to this workflow file. No secrets or provider credentials.
- **TEST EVIDENCE:** file committed and read back. GitHub Actions workflow API lookup result: "{\"id\":476508173,\"node_id\":\"W_kwDOWJX-Rs4cZvAN\",\"name\":\"ComfyUI CPU Runtime Smoke Test\",\"path\":\".github/workflows/comfyui-cpu-runtime-smoke.yml\",\"state\":\"active\",\"created_at\":\"2027-01-01T14:05:49.000+05:30\",\"updated_at\":\"2027-01-01T14:05:49.000+05:30\",\"url\":\"https://api.github.com/repos/sanskaroot/root-media-cloud/actions/workflows/476508173\",\"html_url\":\"https://github.com/sanskaroot/root-media-cloud/blob/main/.github/workflows/comfyui-cpu-runtime-smoke.yml\",\"badge_url\":\"https://github.com/sanskaroot/root-media-cloud/workflows/ComfyUI%20CPU%20Runtime%20Smoke%20Test/badge.svg\"}". No run was returned for the commit at readback time; runtime boot is therefore NOT YET VERIFIED.
- **SECURITY & EXECUTION-BOUNDARY:** CPU-only GitHub-hosted runner; no GPU, paid provider, secret, laptop, or external generation API. 25-minute timeout. This is deliberately a runtime smoke test only; it does not download a checkpoint, run inference, create PNGs, or claim image quality/alpha.
- **BLOCKERS:** actual image inference still needs a public/licensed checkpoint and an alpha-capable ComfyUI API workflow. No verified model/workflow has been added. Generated PNG count remains 0/245. Workflow execution evidence is pending.
- **STATUS:** PARTIAL — GitHub CPU ComfyUI boot workflow committed; image generation not yet achieved.


### Immediate GitHub execution attempt — 2027-01-01

- User instruction: proceed now; do not return another planning-only response.
- Next action: trigger the existing ComfyUI CPU runtime smoke workflow through its path-scoped push trigger, then inspect its actual Actions run and logs.
- This smoke test verifies ComfyUI boot only; it does not generate PNGs. The image-inference gate remains closed until a legally accessible checkpoint and an alpha-capable 720×1280 API workflow are verified.
- No asset may be counted unless a real PNG is produced and its dimensions/transparency validated.
- REGISTER FIRST recorded before triggering. Current verified PNG count remains 0/245.


### ComfyUI execution trigger result — 2027-01-01

- **IMPLEMENTED:** re-committed the path-scoped CPU smoke workflow to attempt a push-triggered run. Trigger commit: `85708c2ea83f9014c6b8dc8bc68fa66fdabc11f1`; workflow blob readback: `867c9343f373149f125d9f3e8a891d4e86b685b3`.
- **TEST EVIDENCE:** `fetch_commit_workflow_runs` for that exact commit and event `push` returned an empty run list. The connected GitHub tools expose no workflow-dispatch operation; direct Actions runs-list endpoint was rejected by the connector. No workflow run or ComfyUI runtime boot is claimed.
- **INTEGRATED:** workflow remains committed and recognized as active from prior workflow lookup. No image inference workflow, checkpoint, or alpha workflow has been verified.
- **OUTPUT:** generated PNGs remain **0/245**. No placeholder or opaque images added.
- **SECURITY & EXECUTION-BOUNDARY:** no secrets, paid provider, GPU service, laptop, or chat image generation.
- **BLOCKER:** GitHub Actions execution cannot be started or inspected through the currently connected GitHub capability; the ComfyUI smoke trigger produced no observable run. Real PNG production remains blocked, not complete.
- **STATUS:** PARTIAL — repository implementation present; runtime execution and actual assets not achieved.


### ComfyUI CPU runtime smoke — verified run — 2027-01-01

- TEST EVIDENCE: user manually dispatched workflow run 53114885797 (run number 4); conclusion success. Job boot-comfyui (164476812489) completed successfully.
- RUNTIME PROOF: GitHub-hosted Ubuntu 26.04 runner booted ComfyUI fork commit 507b58302b1a4c466d64be50aca5173c88c30da6; /system_stats returned ComfyUI 0.50.0, Python 3.11.18, PyTorch 2.16.0+cpu, device type CPU, approximately 16 GB RAM. Log contains COMFYUI_API_BOOT_PASS.
- LIMIT: workflow explicitly did not load a checkpoint or run inference. It tested no transparent-alpha workflow, no 720×1280 PNG, and no visual quality. Run artifacts list is empty.
- OUTPUT: actual generated PNG count remains 0/245. CPU runtime boot is verified; image generation is not.
- SECURITY & EXECUTION-BOUNDARY: CPU-only GitHub runner; no paid GPU, provider, credentials or laptop execution.
- STATUS: PARTIAL — runtime boot proven; model + API workflow + inference still absent.


## Alternative inference route — open Diffusers model pilot — 2027-01-01

User said to proceed using whichever route works. ComfyUI smoke run proved only API boot and no checkpoint/workflow is present in the fork. To avoid waiting on that missing API graph, the next bounded attempt is a repository-owned GitHub Actions CPU pilot using the public Hugging Face model Lykon/dreamshaper-8 (model card: CreativeML OpenRAIL-M; Diffusers; https://huggingface.co/Lykon/dreamshaper-8). Its 8.22 GB repository size and CPU inference cost make feasibility uncertain. First generate exactly 3 real 720×1280 inventory-mapped artworks, produce true transparent alpha, overlay exact word tokens, validate files and visually inspect. Do not run 245 until pilot QC passes. No API key, paid service, GPU rental, laptop or chat image generation. Existing output remains 0/245. STATUS: REGISTERED; implementation pending.


## Open-model CPU pilot implementation — 2027-01-01

- **IMPLEMENTED:** added `scripts/open-model-word-png-pilot.py` (commit `cbc1cfac3a26d7f60b7387f894aeef8fc93174ff`; current blob `4d74390c43ff5d1997fdecb396cbdfc09260b5a4`). It reads the canonical 245-entry inventory, maps scene-specific prompts, runs Lykon/dreamshaper-8 through Diffusers on CPU, cuts out the background with rembg, overlays the exact source token using Noto Devanagari typography, and validates 720×1280 RGBA PNG alpha.
- **INTEGRATED:** added `.github/workflows/open-model-word-png-pilot.yml`, workflow ID `476539644`, manual dispatch plus narrow path push trigger. It is capped at exactly 3 pilot entries, uses public model downloads only, runs CPU-only, uploads a temporary 7-day preview artifact, and commits validated PNGs into the inventory's repository paths. Workflow commit `0202b5490e2a3cdadedd837533df78a56f990a0d`; workflow blob readback `200f1b8d212c331326d5af38ffb13403b7420e34`.
- **REUSED:** existing 245-entry inventory and per-scene guidance; no paid provider, API key, model host token, GPU rental, laptop or ChatGPT image generation.
- **TEST EVIDENCE:** script and workflow read back from GitHub; workflow is active at https://github.com/sanskaroot/root-media-cloud/actions/workflows/476539644. Model card currently identifies Diffusers and CreativeML OpenRAIL-M at https://huggingface.co/Lykon/dreamshaper-8. GitHub connector push did not create a run and the available connected GitHub actions do not expose workflow_dispatch. No model download or inference log exists yet.
- **SECURITY & EXECUTION-BOUNDARY:** public model weights only; no new secrets or external inference service. Runner is CPU-only with 6-hour timeout. Workflow writes only the three pilot PNGs after technical QC.
- **BLOCKERS:** workflow must be manually dispatched in GitHub Actions because this connected GitHub integration has no dispatch action and commits made through the connector do not start the run. CPU feasibility, background removal, actual transparency and visual quality remain untested.
- **OUTPUT TRUTH:** still **0/245 PNGs generated**. No output artifact exists. Do not run the 245 batch until three pilot files are produced and visually approved.
- **STATUS:** PARTIAL — actual model-based pipeline is implemented; execution is awaiting one manual workflow dispatch.
