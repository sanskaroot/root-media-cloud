import argparse
import json
import sys
import torch

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-dir", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--voice", default="satvik")
    parser.add_argument("--threads", type=int, default=1)
    args = parser.parse_args()
    request = json.load(sys.stdin)
    text = str(request.get("text", "")).strip()
    if not text:
        raise SystemExit("empty input text")
    if args.threads < 1 or args.threads > 2:
        raise SystemExit("Mithi CPU threads must be 1 or 2")
    torch.set_num_threads(args.threads)
    torch.set_num_interop_threads(1)
    torch.manual_seed(0)
    sys.path.insert(0, args.model_dir)
    from mithi_tts import Mithi
    tts = Mithi(args.model_dir, device="cpu")
    audio = tts.synthesize(text, lang="hi", voice=args.voice)
    tts.save(audio, args.out)

if __name__ == "__main__":
    main()
