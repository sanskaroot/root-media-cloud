#!/usr/bin/env python3
"""Modal A10G LoRA Fine-Tuning Pipeline for User's Custom Voice (sanskaroot-voice-lora).

Workflow:
  1. Prepare dataset locally (or from GitHub Release):
     python3 lora_train_modal.py prepare --input raw_12min.m4a --out-dir ./lora_ds
     (Splits on natural pauses into 3-11s dry 24kHz WAV clips + transcribes via faster-whisper)
  2. Upload dataset to Modal Volume:
     modal volume put sanskaroot-voices ./lora_ds /lora_datasets/suraj_v1 --force
  3. Run LoRA training on Modal A10G GPU (~$0.50-$1.50 in free credits):
     modal run lora_train_modal.py --dataset-dir /voices/lora_datasets/suraj_v1 --out-name suraj_v1
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

import modal

APP_NAME = "sanskaroot-voice-lora-trainer"
VOICE_VOL_NAME = "sanskaroot-voices"
CACHE_VOL_NAME = "chatterbox-hf-cache"
VOICES_DIR = "/voices"
CACHE_DIR = "/root/.cache/huggingface"

train_image = (
    modal.Image.debian_slim(python_version="3.12")
    .apt_install("ffmpeg", "libsndfile1", "git")
    .uv_pip_install(
        "chatterbox-tts==0.1.7",
        "peft==0.18.0",
        "accelerate>=0.34.0",
        "datasets>=2.20.0",
        "transformers>=4.46.0",
        "faster-whisper>=1.1.0",
        "numpy>=1.26.0",
        "setuptools==81.0.0",
    )
)

voices_vol = modal.Volume.from_name(VOICE_VOL_NAME, create_if_missing=True)
cache_vol = modal.Volume.from_name(CACHE_VOL_NAME, create_if_missing=True)
app = modal.App(APP_NAME, image=train_image)


def prepare_dataset_local(input_audio: pathlib.Path, out_dir: pathlib.Path, whisper_model: str = "small"):
    """Split long 10-15m recording into clean 3-11s dry clips & transcribe with faster-whisper."""
    from faster_whisper import WhisperModel

    out_dir.mkdir(parents=True, exist_ok=True)
    clips_dir = out_dir / "clips"
    clips_dir.mkdir(exist_ok=True)

    # 1. Clean full recording (de-reverb gate + highpass + denoise)
    clean_full = out_dir / "clean_full.wav"
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(input_audio),
            "-af", "highpass=f=90,afftdn=nf=-26,agate=threshold=-38dB:ratio=2.5:attack=5:release=90,loudnorm=I=-16.0:TP=-1.5",
            "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(clean_full),
        ],
        check=True,
    )

    # 2. Segment via faster-whisper VAD utterances (cleanest 3-11s natural sentences)
    model = WhisperModel(whisper_model, device="cpu", compute_type="int8")
    segments, _ = model.transcribe(str(clean_full), language="hi", vad_filter=True)

    manifest = []
    idx = 0
    for seg in segments:
        dur = float(seg.end) - float(seg.start)
        text = seg.text.strip()
        if dur < 2.2 or dur > 11.5 or len(text) < 8:
            continue
        clip_name = f"clip_{idx:04d}.wav"
        clip_path = clips_dir / clip_name
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-ss", f"{max(0.0, seg.start - 0.05):.3f}",
                "-to", f"{seg.end + 0.08:.3f}",
                "-i", str(clean_full),
                "-af", "afade=t=in:d=0.01,areverse,afade=t=in:d=0.015,areverse",
                "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(clip_path),
            ],
            check=True,
        )
        manifest.append({"audio": f"clips/{clip_name}", "text": text, "duration": round(dur, 2)})
        idx += 1

    (out_dir / "metadata.jsonl").write_text(
        "\n".join(json.dumps(m, ensure_ascii=False) for m in manifest) + "\n",
        encoding="utf-8",
    )
    total_mins = sum(m["duration"] for m in manifest) / 60.0
    print(f"[PREPARE] Saved {len(manifest)} clean clips ({total_mins:.1f} min) to {out_dir}")


def _slice_on_gpu(raw_wav: pathlib.Path, ds_path: pathlib.Path):
    """Fast GPU VAD + Whisper transcription directly inside Modal A10G (~15s for 12m audio)."""
    import numpy as np
    from faster_whisper import WhisperModel

    clips_dir = ds_path / "clips"
    clips_dir.mkdir(parents=True, exist_ok=True)

    def load_16k(p: pathlib.Path) -> np.ndarray:
        res = subprocess.run(
            ["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", "16000", "pipe:1"],
            capture_output=True, check=True,
        )
        return np.frombuffer(res.stdout, dtype=np.float32)

    print(f"[PREPARE-GPU] Transcribing & slicing {raw_wav} ...")
    w_model = WhisperModel("small", device="cuda", compute_type="float16")
    audio_16k = load_16k(raw_wav)
    segments, _ = w_model.transcribe(audio_16k, language=None, vad_filter=True, vad_parameters=dict(min_silence_duration_ms=250))

    manifest = []
    idx = 0
    for seg in segments:
        dur = float(seg.end) - float(seg.start)
        text = seg.text.strip()
        if dur < 1.8 or dur > 22.0 or len(text) < 6:
            continue
        clip_name = f"clip_{idx:04d}.wav"
        clip_path = clips_dir / clip_name
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-ss", f"{max(0.0, seg.start - 0.04):.3f}",
            "-to", f"{seg.end + 0.06:.3f}",
            "-i", str(raw_wav),
            "-af", "afade=t=in:d=0.01,areverse,afade=t=in:d=0.015,areverse",
            "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(clip_path),
        ], check=True)
        clip_16k = load_16k(clip_path)
        c_segs, info = w_model.transcribe(clip_16k, language=None, vad_filter=False)
        c_text = " ".join(s.text.strip() for s in c_segs).strip()
        lang = "en" if info.language == "en" else "hi"
        final_text = c_text if (lang == "en" and len(c_text) >= 8) else text
        if lang == "hi" and not re.search(r"[\u0900-\u097F]", final_text):
            final_text = text
        manifest.append({"audio": f"clips/{clip_name}", "text": final_text, "lang": lang, "duration": round(dur, 2)})
        idx += 1

    (ds_path / "metadata.jsonl").write_text("\n".join(json.dumps(m, ensure_ascii=False) for m in manifest) + "\n", encoding="utf-8")
    voices_vol.commit()
    hi_cnt = sum(1 for m in manifest if m["lang"] == "hi")
    en_cnt = sum(1 for m in manifest if m["lang"] == "en")
    tot_min = sum(m["duration"] for m in manifest) / 60.0
    print(f"[PREPARE-GPU] Saved {len(manifest)} clips ({hi_cnt} hi, {en_cnt} en, {tot_min:.2f} min) to {ds_path}")


@app.function(
    gpu="A10G",
    timeout=3600,
    volumes={VOICES_DIR: voices_vol, CACHE_DIR: cache_vol},
)
def train_lora_remote(
    dataset_dir: str = "/voices/lora_datasets/suraj_v1",
    raw_wav: str = "/voices/raw/track12_clean_24k.wav",
    out_name: str = "suraj_v1",
    epochs: int = 12,
    lr: float = 2e-4,
    reslice: bool = False,
):
    """Fine-tune Chatterbox Multilingual T3 backbone with PEFT LoRA on Modal A10G."""
    import torch
    import torch.nn.functional as F
    import torchaudio as ta
    from peft import LoraConfig, get_peft_model
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS

    voices_vol.reload()
    ds_path = pathlib.Path(dataset_dir)
    meta_path = ds_path / "metadata.jsonl"
    if reslice or not meta_path.exists():
        raw_p = pathlib.Path(raw_wav)
        if not raw_p.exists():
            raise FileNotFoundError(f"Missing both {meta_path} and {raw_p}")
        _slice_on_gpu(raw_p, ds_path)

    items = [json.loads(line) for line in meta_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    print(f"[LORA-TRAIN] Loaded {len(items)} clips from {ds_path}")

    model = ChatterboxMultilingualTTS.from_pretrained(device="cuda")
    cache_vol.commit()

    # Freeze all base T3 params so only LoRA adapters retain gradients
    for p in model.t3.parameters():
        p.requires_grad_(False)

    # Configure PEFT LoRA on the T3 LLaMA transformer attention projections
    lora_cfg = LoraConfig(
        r=16,
        lora_alpha=32,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
        lora_dropout=0.05,
        bias="none",
    )
    t3_peft = get_peft_model(model.t3.tfmr, lora_cfg)
    t3_peft.print_trainable_parameters()

    optimizer = torch.optim.AdamW(t3_peft.parameters(), lr=lr, weight_decay=0.01)
    t3_peft.train()

    # Reference speaker conditioning from first high-energy clip
    ref_clip = str(ds_path / items[0]["audio"])
    with torch.no_grad():
        model.prepare_conditionals(ref_clip, exaggeration=0.45)

    sot = int(model.t3.hp.start_text_token)
    eot = int(model.t3.hp.stop_text_token)
    sos = int(model.t3.hp.start_speech_token)
    eos = int(model.t3.hp.stop_speech_token)

    import copy, traceback
    for epoch in range(1, epochs + 1):
        total_loss = 0.0
        steps = 0
        warn_cnt = 0
        for row in items:
            wav_p = str(ds_path / row["audio"])
            txt = row["text"]
            lang_id = row.get("lang", "hi")
            try:
                wav, sr = ta.load(wav_p)
                wav_16k = ta.functional.resample(wav, sr, 16000) if sr != 16000 else wav
                wav_16k = wav_16k.to("cuda")
                with torch.no_grad():
                    s_tokens, _ = model.s3gen.tokenizer(wav_16k)
                    t_tokens = model.tokenizer.text_to_tokens(txt, language_id=lang_id).to("cuda")
                    if t_tokens.dim() == 1:
                        t_tokens = t_tokens.unsqueeze(0)
                    if s_tokens.dim() == 1:
                        s_tokens = s_tokens.unsqueeze(0)
                    if int(t_tokens[0, 0]) != sot:
                        t_tokens = torch.cat([torch.tensor([[sot]], device="cuda"), t_tokens], dim=1)
                    if int(t_tokens[0, -1]) != eot:
                        t_tokens = torch.cat([t_tokens, torch.tensor([[eot]], device="cuda")], dim=1)
                    if int(s_tokens[0, 0]) != sos:
                        s_tokens = torch.cat([torch.tensor([[sos]], device="cuda"), s_tokens], dim=1)
                    if int(s_tokens[0, -1]) != eos:
                        s_tokens = torch.cat([s_tokens, torch.tensor([[eos]], device="cuda")], dim=1)

                cond_step = copy.deepcopy(model.conds.t3)
                optimizer.zero_grad()
                out = model.t3.forward(
                    t3_cond=cond_step,
                    text_tokens=t_tokens,
                    text_token_lens=torch.tensor([t_tokens.shape[-1]], device="cuda"),
                    speech_tokens=s_tokens,
                    speech_token_lens=torch.tensor([s_tokens.shape[-1]], device="cuda"),
                    training=True,
                )
                s_logits = out.speech_logits[:, :-1, :].contiguous()
                s_targets = s_tokens[:, 1:].contiguous()
                loss_speech = F.cross_entropy(s_logits.view(-1, s_logits.size(-1)), s_targets.view(-1))
                t_logits = out.text_logits[:, :-1, :].contiguous()
                t_targets = t_tokens[:, 1:].contiguous()
                loss_text = F.cross_entropy(t_logits.view(-1, t_logits.size(-1)), t_targets.view(-1))
                loss = loss_speech + 0.1 * loss_text
                loss.backward()
                torch.nn.utils.clip_grad_norm_(t3_peft.parameters(), 1.0)
                optimizer.step()
                total_loss += float(loss.item())
                steps += 1
            except Exception as exc:
                if warn_cnt < 2 and epoch == 1:
                    print(f"[LORA-WARN] Step skipped ({exc})\n{traceback.format_exc()}")
                    warn_cnt += 1
                continue
        if steps == 0:
            raise RuntimeError("All training steps failed; check T3 forward/loss signature!")
        avg_loss = total_loss / steps
        print(f"[LORA-TRAIN] Epoch {epoch}/{epochs} | steps={steps} | avg_loss={avg_loss:.4f}")

    save_dir = pathlib.Path(VOICES_DIR) / "lora" / re.sub(r"[^a-zA-Z0-9_-]", "", out_name)
    save_dir.mkdir(parents=True, exist_ok=True)
    t3_peft.save_pretrained(str(save_dir))
    voices_vol.commit()
    print(f"[LORA-TRAIN] Saved trained LoRA adapter to {save_dir}")
    return str(save_dir)


@app.local_entrypoint()
def main(
    dataset_dir: str = "/voices/lora_datasets/suraj_v1",
    raw_wav: str = "/voices/raw/track12_clean_24k.wav",
    out_name: str = "suraj_v1",
    epochs: int = 12,
    reslice: bool = False,
):
    out = train_lora_remote.remote(
        dataset_dir=dataset_dir, raw_wav=raw_wav, out_name=out_name, epochs=epochs, reslice=reslice
    )
    print("DONE:", out)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "prepare":
    p = argparse.ArgumentParser()
    p.add_argument("cmd")
    p.add_argument("--input", required=True)
    p.add_argument("--out-dir", default="./lora_ds")
    p.add_argument("--whisper-model", default="small")
    args = p.parse_args()
    prepare_dataset_local(pathlib.Path(args.input), pathlib.Path(args.out_dir), whisper_model=args.whisper_model)
