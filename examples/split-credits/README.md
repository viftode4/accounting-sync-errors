# Which Printify order got the credit?

Two supplier orders cost $12 each. The wallet closes at $24 in all four examples. Only the credit references tell you which order received each installment.

[Shopify order 8101](split-shop.csv) has a $30 customer refund and [two fulfillment records](split-print.csv). These are fictional rows for a spreadsheet test. The customer refund and supplier credits are separate events.

| Wallet file | PF-901 | PF-902 | What to check |
| --- | --- | --- | --- |
| [One credit each](split-both.csv) | $12 | $12 | One line per supplier order |
| [Both on the first](split-duplicate.csv) | $24 | $0 | Check why both credits name PF-901 |
| [First split](split-first.csv) | $3 + $9 | $5 + $7 | PF-901 appears on wallet lines 3 and 4 |
| [Second split](split-second.csv) | $5 + $7 | $3 + $9 | PF-901 appears on lines 5 and 6 |

The last two files have identical amounts in the same sequence. Even the total credited to each supplier order agrees. If the audit leaves out the supplier reference on each wallet row, a reviewer cannot reconstruct the difference from those totals.

## Reproduce the comparison

Open the CSVs side by side or run `python3 trace.py` from this folder with Python 3.9 or newer. The script reads only the six included files. They use a simplified wallet ledger inspired by a [Shopify Community discussion](https://community.shopify.com/t/733094/14). The files do not reproduce native export formats.

For a real discrepancy, keep the wallet line, amount, currency, supplier order ID and Shopify order ID together. Check the original credit confirmation before deciding whether a repeated reference represents a second installment or a mistake. A customer refund alone cannot establish what the supplier owes.

If one Shopify sale is missing or duplicated in your accounting app, [see a sample €49 written diagnosis](https://iftodo.ai/sales-sync-diagnosis?utm_source=github&utm_medium=split_credits&utm_campaign=one_sale). For a supplier reimbursement dispute or a full wallet reconciliation, skip that service.

Made by SLIME
