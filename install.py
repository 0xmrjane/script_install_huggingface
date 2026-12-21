"""Install the pinned OpenThai OCR runtime using Python 3.12."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import sys

REPO = "iapp/OpenThai2.2-OCR-Markdown-20261127"
REV = "015aebd216f6cf3c5afd74121e252ef12042569b"
SHA256 = "3ce18a7617c7e67ed8759a38292e57e88986ae22850a52528bc925b5d5116526"


def check_weights(model):
    with (model / "model.safetensors").open("rb") as weights:
        if hashlib.file_digest(weights, "sha256").hexdigest() != SHA256:
            raise SystemExit("Unexpected model checksum. Check the download.")


def verify(model):
    os.environ["HF_HUB_OFFLINE"] = "1"
    sys.path.insert(0, str(model))
    import pypdfium2
    import torch
    from transformers import AutoModel, AutoProcessor, GenerationConfig
    from nemotron_parse.inference import DocumentParser, TransformersBackend

    torch.set_num_threads(min(6, torch.get_num_threads()))
    network = AutoModel.from_pretrained(
        str(model), trust_remote_code=True, dtype=torch.float32
    ).eval()
    processor = AutoProcessor.from_pretrained(str(model), trust_remote_code=True)
    generation = GenerationConfig.from_pretrained(str(model))
    with DocumentParser(backend=TransformersBackend(network, processor, generation)):
        print("Offline CPU model loaded successfully.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path(__file__).parent / "runtime",
                        help="Installation folder (default: runtime next to install.py)")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    root = args.target.resolve()
    model = root / "model"
    env = root / "env"
    python = env / "Scripts" / "python.exe"

    def run(*command):
        subprocess.run([python, *command], check=True)

    if not args.verify_only:
        if sys.version_info[:2] != (3, 12) or sys.maxsize <= 2**32:
            parser.error("Use 64-bit Python 3.12")
        if model.exists() and any(model.iterdir()):
            metadata = model / ".cache/huggingface/download/config.json.metadata"
            if not metadata.exists() or metadata.read_text().splitlines()[:1] != [REV]:
                parser.error("Unknown model directory. Choose a new --target.")
        if not python.exists():
            subprocess.run([sys.executable, "-m", "venv", env], check=True)
        run("-m", "pip", "install", "huggingface_hub==1.33.0")
        run("-c", "from huggingface_hub import snapshot_download; "
            "import sys; snapshot_download(sys.argv[1], revision=sys.argv[2], "
            "local_dir=sys.argv[3])", REPO, REV, model)
    if not python.exists():
        parser.error(f"Missing {python}")
    check_weights(model)
    if not args.verify_only:
        run("-m", "pip", "install", model, "torch==2.13.0", "torchvision==0.28.0",
            "transformers==5.19.0", "pypdfium2==5.15.2", "huggingface_hub==1.33.0")
    run("-m", "pip", "check")
    subprocess.run(
        [python, "-c", "from install import verify, Path; import sys; verify(Path(sys.argv[1]))",
         model], cwd=Path(__file__).resolve().parent, check=True)


if __name__ == "__main__":
    main()
