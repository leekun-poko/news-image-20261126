# Entry point for the 26 November 2026 news-image entry.
# The picture itself is entry.png beside this file; the grader runs this
# program twice with no network and expects the same bytes in /output.
# Locally, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET_NAME = "entry.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    source = HERE / TARGET_NAME
    if not source.is_file():
        raise SystemExit(f"missing {TARGET_NAME} next to main.py")
    shutil.copyfile(source, out_dir / TARGET_NAME)
    print(f"wrote {out_dir / TARGET_NAME} ({source.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
