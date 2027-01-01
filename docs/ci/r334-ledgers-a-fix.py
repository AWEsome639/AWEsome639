from pathlib import Path

p = Path(__file__).resolve().parent / "r334-ledgers-a.py"
s = p.read_text()
bad = 'assert t2.count("426,473") == 3, t2.count("426,473")\nassert t2.count("424,857") == 2, t2.count("424,857")\n'
good = 'assert t2.count("426,473") == 2, t2.count("426,473")\nassert t2.count("424,857") == 1, t2.count("424,857")\n'
assert s.count(bad) == 1, s.count(bad)
p.write_text(s.replace(bad, good))
print("fixed ->", len(p.read_text().encode()))
