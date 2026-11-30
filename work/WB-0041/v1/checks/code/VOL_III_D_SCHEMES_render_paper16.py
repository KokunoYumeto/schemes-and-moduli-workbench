#!/usr/bin/env python3
"""Render Paper XVI; image creation alone does not certify visual inspection."""
import argparse
import hashlib
import json
from pathlib import Path
import fitz

parser = argparse.ArgumentParser()
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
pdf = root / 'paper/VOL_III_D_SCHEMES_16_period_operators.pdf'
args.output.mkdir(parents=True, exist_ok=True)
pages = []
with fitz.open(pdf) as doc:
    for i, page in enumerate(doc):
        dest = args.output / f'page-{i+1:02d}.png'
        page.get_pixmap(matrix=fitz.Matrix(1.6, 1.6)).save(dest)
        pages.append({'page': i+1, 'sha256': hashlib.sha256(dest.read_bytes()).hexdigest()})
record = {'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(), 'pages': pages}
(args.output / 'render_manifest.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps({'pdf_sha256': record['pdf_sha256'], 'page_count': len(pages), 'output': str(args.output)}))
