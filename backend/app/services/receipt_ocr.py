
from pathlib import Path

import pytesseract

from PIL import Image, ImageOps
from pdf2image import convert_from_path


SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".pdf"}

OCR_LANGUAGES = "swe+eng"


def _recognize_image(image: Image.Image) -> str:
    """
    Extract text from a single image using Tesseract.
    """

    # Convert to grayscale
    processed = ImageOps.grayscale(image)

    # Improve contrast
    processed = ImageOps.autocontrast(processed)

    # Run OCR
    return pytesseract.image_to_string(
        processed,
        lang=OCR_LANGUAGES,
        config="--psm 6",
    )


def extract_text(file_path: str | Path) -> str:
    """
    Extract text from a receipt image or PDF.

    Returns the recognized text as a single string.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Receipt file not found: {path}")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format: {path.suffix}"
        )

    pages = []

    if path.suffix.lower() == ".pdf":
        images = convert_from_path(
            str(path),
            dpi=300,
        )

        for page_number, image in enumerate(images, start=1):
            text = _recognize_image(image)

            pages.append(
                f"--- Page {page_number} ---\n{text}"
            )

    else:
        with Image.open(path) as image:
            text = _recognize_image(image)

            pages.append(text)

    return "\n\n".join(pages).strip()
