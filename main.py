"""Save a link as a QR code image."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Sequence


@dataclass(frozen=True)
class QrStyle:
    """Appearance of the generated QR code."""

    box_size: int = 10
    border: int = 2
    fill_color: str = "black"
    back_color: str = "white"


class QrCodeGenerator:
    """Create QR code images in one style."""

    def __init__(self, style: QrStyle) -> None:
        self.style = style

    def generate(self, link: str, output: Path) -> Path:
        """Write a QR code for ``link`` to ``output`` and return the path."""
        if not link.strip():
            raise ValueError("The link must not be empty.")

        import qrcode

        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=self.style.box_size,
            border=self.style.border,
        )
        qr.add_data(link)
        qr.make(fit=True)
        image = qr.make_image(fill_color=self.style.fill_color,
                              back_color=self.style.back_color)
        output.parent.mkdir(parents=True, exist_ok=True)
        image.save(output)
        return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Save a link as a QR code PNG.")
    parser.add_argument("link", help="link or text to encode")
    parser.add_argument("--output", type=Path, default=Path("qr.png"),
                        help="image file to write (default: qr.png)")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        path = QrCodeGenerator(QrStyle()).generate(args.link, args.output)
    except (OSError, ValueError, ImportError) as exc:
        raise SystemExit(f"Error: {exc}")
    print(f"Success! QR code has been saved as: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
