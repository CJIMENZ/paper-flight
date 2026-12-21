"""Offline smoke checks. Run from any directory with Python 3."""
from pathlib import Path
import csv, json, re, wave

root = Path(__file__).resolve().parent.parent
def read(name):
    return (root / name).read_text()

native = read('Source/PaperFlight/FlightMode.cpp')
web = read('Web/game.js')
def numbers(s):
    return list(map(float, s.split(',')))
gates = numbers(re.search(r'const heights=\[(.*?)\]', web)[1])
assert gates == numbers(re.search(r'Heights\[\]=\{(.*?)\}', native)[1])
assert len(gates) == 30 and all(1.3 <= h <= 5.3 for h in gates)
rows = json.loads(read('Web/route.js').split('=', 1)[1].strip().rstrip(';'))
table = list(csv.reader(read('Content/route.csv').splitlines()))
assert len(table) == len(rows)
assert set(r[0] for r in rows) == set(range(6))
for fields, r in zip(table, rows):
    assert len(fields) == 12 and [int(fields[0]), *fields[1:3], *map(float,fields[3:])] == r
    assert fields[1] in ('Cube','Cone','Cylinder','Sphere')
with wave.open(str(root/'Content/Run.wav')) as audio:
    assert audio.getparams()[:4] == (1, 2, 24000, 1440000)
# Check that every gate can be reached even with moderate frame-rate differences.
for fps in (24, 30, 60, 120):
    y, v = 3., 0.
    for n, goal in enumerate(gates):
        for frame in range(fps if n == 0 else fps*2):
            u = max(-1., min(1., (goal-y)*1.6))
            for _ in range(120//fps):
                v += (u*5-v)*7/120
                y = max(.65, min(5.85, y+v/120))
        assert abs(y-goal) <= .92, (fps, n, y)
print('Route parity, music format and 30/30 reachability passed.')
