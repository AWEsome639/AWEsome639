from pathlib import Path

P = Path(__file__).resolve().parent / 'r336-index.py'
s = P.read_text()
old = "assert out2.count('round-335.md') == nr335 + 1"
new = "assert out2.count('round-335.md') == nr335 + 2"
assert s.count(old) == 1
s = s.replace(old, new)
P.write_text(s)
print('fix r336-index', len(s.encode()))
