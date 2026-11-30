#!/usr/bin/env python3
"""Render Paper XIV for manual inspection; rendering is not a visual-check certificate."""
import argparse
import hashlib
import json
from pathlib import Path
import fitz

parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
pdf = root/'paper/VOL_III_D_SCHEMES_14_trace_determinants.pdf'
args.output.mkdir(parents=True, exist_ok=True)
document = fitz.open(pdf)
pages = []
for i, page in enumerate(document):
    dest = args.output/f'page-{i+1:02d}.png'
    page.get_pixmap(matrix=fitz.Matrix(1.6,1.6)).save(dest)
    pages.append({'page':i+1, 'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()})
print(json.dumps({'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(), 'pages':pages}, indent=2))
