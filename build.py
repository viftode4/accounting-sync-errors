"""Rebuild the portable page with Python 3."""
import csv,json,re
from pathlib import Path
with open('guides.csv',encoding='utf8') as f:
 rows=[r for r in csv.DictReader(f) if r['message_or_excerpt']]
for r in rows:
 if not re.fullmatch('[a-z0-9-]+',r['guide']) or r['url']!='https://iftodo.ai/fix/'+r['guide']:
  raise ValueError('Unexpected guide URL')
Path('batch.html').write_text(Path('batch.template').read_text(encoding='utf8').replace('/*DATA*/',json.dumps(rows,ensure_ascii=False).replace('<',r'\u003c')),encoding='utf8')
