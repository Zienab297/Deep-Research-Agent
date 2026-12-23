"""Save the images embedded in a PDF to data/debug/, to inspect them or test OCR.

Run from the repo root:

  python scripts/extract_figure.py data/pdfs/<one>.pdf
"""
import argparse
from pathlib import Path

import pymupdf

from research import config

DEBUG_DIR = config.DATA_DIR / "debug"


def extract_images(pdf_path: Path) -> None:
    DEBUG_DIR.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(pdf_path) as document:
        for page in document:
            for index, image in enumerate(page.get_images(), start=1):
                data = document.extract_image(image[0])
                name = f"{pdf_path.stem}_p{page.number + 1}_{index}.{data['ext']}"
                output = DEBUG_DIR / name
                output.write_bytes(data["image"])
                print(output, data["width"], "x", data["height"])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("pdf", type=Path)
    return parser.parse_args()


if __name__ == "__main__":
    extract_images(parse_args().pdf)