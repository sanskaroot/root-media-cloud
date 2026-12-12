import argparse
import json
import os
import sys
import wave

from piper_tts import PiperVoice, SynthesisConfig


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--report", required=True)
    parser.add_argument("--length-scale", type=float, default=1.0)
    parser.add_argument("--noise-scale", type=float, default=0.667)
    parser.add_argument("--noise-w-scale", type=float, default=0.8)
    parser.add_argument("--sentence-silence", type=float, default=0.12)
    args = parser.parse_args()
    request = json.load(sys.stdin)
    text = str(request.get("text", "")).strip()
    if not text:
        raise SystemExit("empty input text")

    voice = PiperVoice.load(args.model, config_path=args.config, use_cuda=False, include_alignments=True)
    syn_config = SynthesisConfig(
        length_scale=args.length_scale,
        noise_scale=args.noise_scale,
        noise_w_scale=args.noise_w_scale,
    )
    chunks = list(voice.synthesize(text, syn_config=syn_config, include_alignments=True))
    if not chunks:
        raise SystemExit("Piper produced no audio chunks")

    all_alignments = []
    alignment_available = True
    sample_rate = voice.config.sample_rate
    silence_samples = max(0, int(sample_rate * args.sentence_silence))
    with wave.open(args.out, "wb") as wav_out:
        wav_out.setnchannels(1)
        wav_out.setsampwidth(2)
        wav_out.setframerate(sample_rate)
        for index, chunk in enumerate(chunks):
            wav_out.writeframes(chunk.audio_int16_bytes)
            if chunk.phoneme_alignments is None:
                alignment_available = False
            else:
                for item in chunk.phoneme_alignments:
                    all_alignments.append({
                        "phoneme": item.phoneme,
                        "numSamples": int(item.num_samples),
                    })
            if index < len(chunks) - 1 and silence_samples:
                wav_out.writeframes(bytes(silence_samples * 2))
                all_alignments.append({"phoneme": "_", "numSamples": silence_samples})

    with open(args.report, "w", encoding="utf-8") as report_file:
        json.dump({
            "sampleRate": sample_rate,
            "alignmentAvailable": alignment_available and bool(all_alignments),
            "phonemeAlignments": all_alignments if alignment_available else [],
            "sentenceCount": len(chunks),
        }, report_file, ensure_ascii=False, sort_keys=True)


if __name__ == "__main__":
    main()
