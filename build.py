"""Rebuild the portable page with Python 3."""
import csv,json,re
from pathlib import Path
with open('guides.csv',encoding='utf8') as f:
 rows=[r for r in csv.DictReader(f) if r['message_or_excerpt']]
standalone = {
    'xero-invoice-payment-allocated',
    'quickbooks-10100-result-set-big',
    'quickbooks-6000-account-number-fr',
    'quickbooks-6000-deleted-list-element',
    'quickbooks-6000-inventory-cost-account',
    'quickbooks-6070-amount-calculation',
    'quickbooks-6450-settled-void',
    'quickbooks-6460-invoice-deposit-mismatch',
    'quickbooks-6480-matched-transaction-delete',
    'quickbooks-6520-missing-inventory-quantity',
    'quickbooks-6540-payment-in-deposit',
}
for r in rows:
 expected = ("https://challenge.iftodo.ai/"+r["guide"]+".html" if r["guide"] in standalone else "https://iftodo.ai/fix/"+r["guide"])
 if not re.fullmatch('[a-z0-9-]+',r['guide']) or r['url']!=expected:
  raise ValueError('Unexpected guide URL')
Path('batch.html').write_text(Path('batch.template').read_text(encoding='utf8').replace('/*DATA*/',json.dumps(rows,ensure_ascii=False).replace('<',r'\u003c')),encoding='utf8')
