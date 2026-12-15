"""Reproduce the synthetic split-credit example with Python 3."""
import csv
from decimal import Decimal
from pathlib import Path


def rows(name):
    with Path(__file__).with_name(name).open(newline='', encoding='utf-8-sig') as source:
        return list(csv.DictReader(source))


def trace(wallet):
    sale, = rows('split-shop.csv')
    order = sale['Name'].removeprefix('#')
    costs = {}
    credits = {}
    for item in rows('split-print.csv'):
        supplier = item['Printify Order ID']
        if (item['Sales channel order ID'] != order or not supplier or supplier in costs
                or item['Order currency'] != 'USD'):
            raise ValueError('Check the supplier rows')
        costs[supplier] = Decimal(item['Total cost'])
        credits[supplier] = []
    first, *entries, last = rows(wallet)
    if first['Type'] != 'Opening Balance' or last['Type'] != 'Reported Closing Balance':
        raise ValueError('Expected opening and closing balances')
    balance = Decimal(first['Amount'])
    for line, entry in enumerate(entries, 3):
        supplier = entry['Printify Order ID']
        if (entry['Type'] != 'Credit' or entry['Currency'] != 'USD'
                or entry['Sales channel order ID'] != order or supplier not in costs):
            raise ValueError(f'Check wallet line {line}')
        amount = Decimal(entry['Amount'])
        credits[supplier].append((line, amount))
        balance += amount
    if balance != Decimal(last['Amount']):
        raise ValueError('Wallet balance differs')
    print(wallet, 'closing USD', balance)
    for supplier, parts in credits.items():
        print(supplier, 'cost', costs[supplier], 'credits', sum(x[1] for x in parts),
              'wallet lines', [x[0] for x in parts])


if __name__ == '__main__':
    for name in ('split-both.csv', 'split-duplicate.csv', 'split-first.csv', 'split-second.csv'):
        trace(name)
