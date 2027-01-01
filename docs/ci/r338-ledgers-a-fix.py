from pathlib import Path

P = Path(__file__).resolve().parent / 'r338-ledgers-a.py'
s = P.read_text()
old = "assert pout.count('431,453') == 1"
new = "assert pout.count('431,453') == p.count('431,453') + 1"
assert s.count(old) == 1
P.write_text(s.replace(old, new))
print('patched', len(s.encode()), '->', len(P.read_text().encode()))
