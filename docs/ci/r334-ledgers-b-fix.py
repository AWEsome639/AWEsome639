from pathlib import Path

p = Path(__file__).resolve().parent / "r334-ledgers-b.py"
s = p.read_text()
bad = 'assert out.count("94ffe3d") == 3\n'
good = 'assert out.count("94ffe3d") == 4\n'
assert s.count(bad) == 1, s.count(bad)
p.write_text(s.replace(bad, good))
print("fixed ->", len(p.read_text().encode()))
