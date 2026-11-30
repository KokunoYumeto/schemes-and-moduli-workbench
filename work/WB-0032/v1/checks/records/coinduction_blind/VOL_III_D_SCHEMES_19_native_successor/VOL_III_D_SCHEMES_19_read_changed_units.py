#!/usr/bin/env python3
"""Expose effective changed units completely and log exact input hashes."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import sys

OUT = Path(__file__).resolve().parent
P = 'VOL_III_D_SCHEMES_19_'
units = [u for u in json.loads((OUT / (P + 'successor_mapping.json')).read_text())
         if u['successor_changed']]
for argument in sys.argv[1:]:
    number = int(argument)
    unit = units[number - 1]
    path = Path(unit['effective_staged_path'])
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == unit['unit_sha256']
    entry = dict(native_label=unit['native_label'], unit_sha256=unit['unit_sha256'],
                 line_count=len(data.decode().splitlines()),
                 tool_read_at_utc=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
                 scope='complete changed effective file; context, statement and proof')
    print('\nCOMPLETE SUCCESSOR READ ' + json.dumps(entry))
    print(data.decode(), end='')
    print('END COMPLETE SUCCESSOR READ ' + str(number), flush=True)
    with (OUT / (P + 'successor_read_exposures.jsonl')).open('a') as f:
        f.write(json.dumps(entry) + '\n')
