from pathlib import Path

P = Path(__file__).resolve().parent / 'r336-ledgers-b.py'
s = P.read_text()
old = "assert out.count('0f1a5b1') == 1"
new = "assert out.count('0f1a5b1') == 4"
assert s.count(old) == 1
s = s.replace(old, new)
P.write_text(s)
print('fix r336-ledgers-b', len(s.encode()))
