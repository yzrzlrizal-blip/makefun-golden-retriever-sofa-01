"""Write the golden retriever cartoon to the output directory."""

import os
from pathlib import Path

IMAGE = "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main() -> None:
    here = Path(__file__).resolve().parent
    image = (here / IMAGE).read_bytes()
    if not image.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # /output is a mount: clear its files, never remove the directory.
    for child in out.iterdir():
        if child.is_file() and not child.name.startswith("."):
            child.unlink()
    (out / IMAGE).write_bytes(image)


if __name__ == "__main__":
    main()
