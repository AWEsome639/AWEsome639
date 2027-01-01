import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = '表行数与份数句要从上一轮页面里读，不按轮次自推。第 329 行接上时写「一百七十九条 → 一百八十条」、份数句写二百九十四份，两个数都取自 Round 329 落库后的页面。按 `N−36+1` 推一次也能中，但错一次就要多推一支只改一处的补丁，不如读一行。'
P2 = '这一轮三页一共长 1,836 字节：`map.html` 接上第 329 行、`now.html` 四张卡从 325–328 换到 326–329、`index.html` 的 `Latest` 补 R329 一段并将末句改指 `round-329`。三页 179,975 → 181,811，十六页 417,909 → 419,745。合计仍只认十六页现量相加，上一轮那个数只当参照。'
P3 = '这一轮在断言上添了两条判据：`map.html` 里以 `<tr><td>` 开头的行全页二百一十六处、不止第六节那张表的行数，按「表行数」写断言必红；`index.html` 末行改指之后新档案名在整页出现两处，上一轮那个一，是旧名归零的数。另有一处照旧留意：`shortlink-inventory.md` 里上一轮那一对新旧合计各留两处，按「全局唯一」去替换会连带改到上一段。'

p = ROOT / "docs/publish-checks.md"
s = p.read_text()
assert len(s.encode()) == 64709, len(s.encode())
assert s.endswith("站点那支 `cmp` 全等。\n")
assert s.count("## 七") == 1
add = P1 + "\n\n" + P2 + "\n\n" + P3
out = s.rstrip("\n") + "\n\n" + add + "\n"
assert out.count("## 七") == 1
assert out.count("419,745") == 1
assert out.endswith("\n")

# ---------------- shortlink-inventory.md ----------------
q = ROOT / "docs/shortlink-inventory.md"
t = q.read_text()
assert len(t.encode()) == 50104, len(t.encode())
T = t.split("\n")
assert T[2].startswith("时点：Round 329（2027-01-01）。"), T[2][:30]
assert T[2].count("417,909") == 1
T[2] = T[2].replace("时点：Round 329（2027-01-01）。", "时点：Round 330（2027-01-01）。").replace("页面合计 417,909 字节", "页面合计 419,745 字节")
assert T[2].count("419,745") == 1 and T[2].count("417,909") == 0

for k, old, new in [
    (10, "| `map.html` | 112,332 |", "| `map.html` | 113,378 |"),
    (13, "| `now.html` | 21,983 |", "| `now.html` | 22,058 |"),
    (15, "| `index.html` | 45,660 |", "| `index.html` | 46,375 |"),
]:
    assert T[k].startswith(old), (k, T[k][:40])
    T[k] = T[k].replace(old, new)

TAIL = 'Round 330 三页再长 1,836 字节：`map.html` 接上第 329 行（新行 977 字节，两段表后句各续 34 字节），到 113,378（长 1,046）；`now.html` 四张卡从 325–328 换到 326–329，新卡 582 字节、挤掉的 325 那行 504，台账句净长负一字节，相抵净长七十五字节，全页到 22,058；`index.html` 的 `Latest` 补 R329 一段、末句改指 `round-329`，到 46,375（长 715）。三页 179,975 → 181,811，十六页合计 417,909 → 419,745。'

while T and T[-1] == "":
    T.pop()
T += ["", TAIL, ""]
out2 = "\n".join(T)
assert out2.count(TAIL) == 1
assert out2.count("419,745") == 2
assert out2.endswith("\n")

print("publish-checks", len(s.encode()), "->", len(out.encode()), "d", len(out.encode()) - len(s.encode()))
print("shortlink", len(t.encode()), "->", len(out2.encode()), "d", len(out2.encode()) - len(t.encode()))
print("P1", len(P1.encode()), "P2", len(P2.encode()), "P3", len(P3.encode()), "TAIL", len(TAIL.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
