from pathlib import Path

p = Path(__file__).resolve().parent / "r335-ledgers-a.py"
s = p.read_text()
bad = "`index.html` 末行改指之后 `round-333` 归零、`round-344` 不存在，新名 `round-334` 恰两处。"
good = "`index.html` 末行改指之后 `round-333` 归零、`round-334` 恰两处。"
assert s.count(bad) == 1, s.count(bad)
p.write_text(s.replace(bad, good))
print("fixed ->", len(p.read_text().encode()))
