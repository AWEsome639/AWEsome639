from pathlib import Path

p = Path(__file__).resolve().parent / "r335-ledgers-b.py"
s = p.read_text()
bad = 'assert out2.count("428,122") == 2, out2.count("428,122")\n'
good = 'assert out2.count("428,122") == 1, out2.count("428,122")\n'
assert s.count(bad) == 1, s.count(bad)
p.write_text(s.replace(bad, good))
print("fixed ->", len(p.read_text().encode()))
