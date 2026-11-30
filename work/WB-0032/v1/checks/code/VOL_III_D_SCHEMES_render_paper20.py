#!/usr/bin/env python3
"""Render Paper XX with Poppler; rendering is not a visual-review event."""
from pathlib import Path
import argparse,hashlib,json,subprocess
import fitz
parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
D=Path(__file__).resolve().parents[1]
pdf=D/'paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf'
args.output.mkdir(parents=True,exist_ok=True)
with fitz.open(pdf) as doc:
    count=len(doc)
    text='\n'.join(f'\n--- PDF PAGE {i+1} ---\n'+p.get_text(sort=True) for i,p in enumerate(doc))
subprocess.run(['pdftoppm','-r','110','-png',str(pdf),str(args.output/'page')],check=True)
pages=sorted(args.output.glob('page-*.png'));assert len(pages)==count
manifest={'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'renderer':'Poppler pdftoppm','dpi':110,'pages':[{'page':i+1,'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for i,p in enumerate(pages)],'scope':'Rendered only; viewing/read receipts must be recorded separately.'}
(args.output/'render_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
(args.output/'extracted_text.txt').write_text(text)
print(json.dumps({'pages':count,'pdf_sha256':manifest['pdf_sha256'],'output':str(args.output.resolve())}))
