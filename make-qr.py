#!/usr/bin/env python3
"""Generate the Mystery Brains QR codes.

Each brain has its OWN code (80, 2026-11-28: "Scan it and get that brain"):
  - qr/qr-home.png       -> the landing page itself
  - qr/qr-db-cooper.png  -> the Cooper brain file, direct (opens on scan)
  - qr/qr-zodiac.png     -> the Zodiac brain file, direct (opens on scan)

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
    "qr-db-cooper.png": BASE_URL + "db-cooper-brain.html",
    "qr-zodiac.png": BASE_URL + "zodiac-brain.html",
    "qr-ripper.png": BASE_URL + "ripper-brain.html",
    "qr-earhart.png": BASE_URL + "earhart-brain.html",
    "qr-somerton.png": BASE_URL + "somerton-brain.html",
    "qr-dyatlov.png": BASE_URL + "dyatlov-brain.html",
    "gatsby-qr.png": BASE_URL + "gatsby-brain.html",
    "monalisa-qr.png": BASE_URL + "monalisa-brain.html",
    "hinterkaifeck-qr.png": BASE_URL + "hinterkaifeck-brain.html",
    "roanoke-qr.png": BASE_URL + "roanoke-brain.html",
    "gardner-qr.png": BASE_URL + "gardner-brain.html",
    "villisca-qr.png": BASE_URL + "villisca-brain.html",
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
