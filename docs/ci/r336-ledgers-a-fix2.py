from pathlib import Path

P = Path(__file__).resolve().parent / 'r336-ledgers-a.py'
s = P.read_text()
old = "assert s2.count('429,804') == 2"
new = "assert s2.count('429,804') == 1"
assert s.count(old) == 1
s = s.replace(old, new)
P.write_text(s)
print('fix2 r336-ledgers-a', len(s.encode()))
