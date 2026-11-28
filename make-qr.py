#!/usr/bin/env python3
"""Generate the Mystery Brains QR codes.

Each QR points at the download landing page (index.html):
  - qr/qr-home.png       -> the landing page itself
  - qr/qr-db-cooper.png  -> the landing page at the Cooper card  (#db-cooper)
  - qr/qr-zodiac.png     -> the landing page at the Zodiac card  (#zodiac)

HOSTING: BASE_URL below is a PLACEHOLDER until the hosting decision is made.
When the real base URL is set, change that one line and re-run this script —
the codes regenerate in seconds.

Dependency: segno  (pip install segno)
"""
import os
import segno

# --- PLACEHOLDER base URL — replace with the real hosted base when decided ---
BASE_URL = "https://veritaso.github.io/mystery-brains/"

TARGETS = {
    "qr-home.png": BASE_URL,
    "qr-db-cooper.png": BASE_URL + "#db-cooper",
    "qr-zodiac.png": BASE_URL + "#zodiac",
}


def main() -> None:
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qr")
    os.makedirs(out_dir, exist_ok=True)
    for filename, url in TARGETS.items():
        qr = segno.make(url, error="m")
        path = os.path.join(out_dir, filename)
        # scale 24 with a 2-module border lands the PNG around 800-900px
        # across — big enough to print on a card or hold up on a screen.
        qr.save(path, kind="png", scale=24, border=2)
        print(f"{filename}: {url}")


if __name__ == "__main__":
    main()
