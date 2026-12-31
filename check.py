"""Audit the archived simulation signals independently of MATLAB."""
import csv
from pathlib import Path

with Path(__file__).with_name('signals.csv').open() as source:
    rows = [dict((k, float(v)) for k, v in row.items()) for row in csv.DictReader(source)]
assert len(rows) == 72 and rows[-1]['minutes'] == 100
peak = max(rows, key=lambda x: x['G'])
print('Peak glucose:', peak['G'], 'at minute', peak['minutes'])
print('Final error:', rows[-1]['G'] - 100)
print('Maximum output:', max(x['u'] for x in rows))
print('Return to band:', next((x['minutes'] for x in rows
                              if x['minutes'] > 15 and abs(x['G'] - 100) <= 10), 'not observed'))
for gain in (0.001, 0.003):
    residual = max(abs(x['u'] - min(5, max(0, gain * (x['G'] - 100)))) for x in rows)
    print(f'Kp = {gain}, largest absolute residual = {residual:.8g}')
    if gain == 0.003:
        assert residual < 1e-10
