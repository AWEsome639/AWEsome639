from pathlib import Path

P = Path(__file__).resolve().parent / 'r339-index.py'
s = P.read_text()
old = "assert M[q].endswith('新行里的范围从此手写、不进替换。')"
new = "assert M[q].endswith('新行里的范围此后手写、不进替换。')"
assert s.count(old) == 1, s.count(old)
P.write_text(s.replace(old, new))
print('patched', len(s.encode()))
