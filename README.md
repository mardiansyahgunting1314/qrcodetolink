# qrcodetolink

A command-line Python tool that saves a link as a QR code PNG.

## Features

- Takes the link as an argument
- Writes a black-on-white image to the path you choose
- Creates the output folder if needed

## Requirements

- Python 3.9 or later
- `qrcode` with the Pillow extra (`qrcode[pil]`)

## Installation

```bash
git clone https://github.com/mardiansyahgunting1314/qrcodetolink.git
cd qrcodetolink
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py "https://example.com"
python main.py "https://example.com" --output codes/site.png
```

| Argument | Description | Default |
| --- | --- | --- |
| `link` | Link or text to encode | required |
| `--output` | Image file to write | `qr.png` |

An existing file at the output path is overwritten. The style (error correction L, box size 10, border 2) is defined in `main.py`.

## Tests

```bash
python -m unittest discover -s tests
```

## Project structure

```text
main.py            # QrStyle, QrCodeGenerator and the CLI
tests/             # unit tests
requirements.txt
```

## Limitations

- One QR code per run.
- The border of 2 modules is narrower than the 4 that the QR specification recommends, so leave some blank space around the image when placing it.
