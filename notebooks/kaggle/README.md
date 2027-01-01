# Kaggle Wan 2.1 T2V 1.3B Pilot

## Open and run

1. Download the notebook: [wan21_t2v_13b_pilot.ipynb](https://raw.githubusercontent.com/sanskaroot/root-media-cloud/feat/kaggle-wan21-t2v-pilot/notebooks/kaggle/wan21_t2v_13b_pilot.ipynb).
2. In Kaggle, create a new Notebook and use **File → Import Notebook** to upload the downloaded `.ipynb`.
3. In Notebook Settings, select **GPU** (T4 if offered) and switch **Internet ON**.
4. Click **Run All**. The first run downloads the model and dependencies, so it may take time.
5. When complete, download `wan21_t2v_pilot.zip` from the Kaggle Output panel. It contains three MP4 clips, `manifest.json`, and `hardware.json`.

The notebook is configured for a three-clip pilot, 832×480, 33 frames at 16 fps, FP16, and CPU offload. It uses GPU 0 only. It validates each MP4 with ffprobe and checkpoints the manifest after every clip.

## Important usage boundary

Kaggle's Terms of Use restrict use to personal/internal/non-commercial use unless otherwise permitted in writing. Do not use Kaggle-generated outputs for monetized or commercial Root Media Cloud production without written Kaggle permission. The registered Wan 2.2 + Modal H100 pipeline remains the production route.

## Output and resume

Outputs are written to `/kaggle/working/wan21_t2v_pilot/`. The notebook skips a clip only when its MP4 exists and passes ffprobe. Kaggle session storage is not a substitute for an external durable backup; download the output ZIP after a successful run.

## One-click Kaggle import

Open this link while signed in to Kaggle; it imports the notebook from this public GitHub branch:

https://www.kaggle.com/notebooks/welcome?src=https://github.com/sanskaroot/root-media-cloud/blob/feat/kaggle-wan21-t2v-pilot/notebooks/kaggle/wan21_t2v_13b_pilot.ipynb

After import, set **Accelerator = GPU** and **Internet = ON**, then press **Run All**.
