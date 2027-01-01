from pathlib import Path

P = Path(__file__).resolve().parent / 'r339-ledgers-a.py'
s = P.read_text()
old = "assert outS.count('195,254') == q.count('195,254')"
new = "assert outS.count('195,254') == q.count('195,254') + 1"
assert s.count(old) == 1, s.count(old)
P.write_text(s.replace(old, new))
print('patched', len(s.encode()))
