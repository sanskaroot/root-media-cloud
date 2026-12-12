# Voice stage

Requires a valid GATE 2 script approval. Generates one WAV per narrated scene into a private output directory outside the public repository. The canonical film record stores the asset ID, audio SHA-256, model/engine revision and license, sample count/rate, measured duration and word timings.

The stage is PARTIAL if the voice is not human-approved, license status is pending/rejected, or any line lacks verified word timing. It never fabricates equal-duration word timings. Existing files are reused only when the matching script hash and recorded audio hash verify; untracked or changed outputs fail closed.
