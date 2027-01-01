import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------------- reading-map.md ----------------
p = ROOT / "docs/reading-map.md"
s = p.read_text()
assert len(s.encode()) == 91782, len(s.encode())
L = s.split("\n")
assert L[4].count("Round 330") == 1
L[4] = L[4].replace("Round 330", "Round 331")

for k, old, new in [
    (12, "| 首页 | `index.html` | 46,375 | `e41cd78` |", "| 首页 | `index.html` | 47,021 | `9397ae5` |"),
    (19, "| Map | `map.html` | 113,378 | `e41cd78` |", "| Map | `map.html` | 114,421 | `9397ae5` |"),
    (20, "| Now | `now.html` | 22,058 | `e41cd78` |", "| Now | `now.html` | 22,122 | `9397ae5` |"),
]:
    assert L[k].startswith(old), (k, L[k][:50])
    L[k] = L[k].replace(old, new)

assert L[50].count("140,835 字节") == 1 and L[50].count("表体止于第 329 行") == 1
L[50] = L[50].replace("140,835 字节", "141,870 字节").replace("表体止于第 329 行", "表体止于第 330 行")
assert L[51].count("132,917 字节") == 1 and L[51].count("表行一百八十条") == 1 and L[51].count("数据 153–329") == 1
L[51] = (L[51].replace("132,917 字节", "134,367 字节")
         .replace("表行一百八十条", "表行一百八十一条")
         .replace("数据 153–329", "数据 153–330"))
assert L[52].count("表体止于第 329 行") == 1
L[52] = L[52].replace("表体止于第 329 行", "表体止于第 330 行")
assert L[54].count("65,830 字节") == 1 and L[54].count("50,604 字节") == 1
L[54] = L[54].replace("65,830 字节", "67,022 字节").replace("50,604 字节", "51,101 字节")

P1 = ('站点三页这一轮到 114,421 / 22,122 / 47,021（`9397ae5`），十六页合计 421,498。'
      '`map.html` 接上第 330 行、两段表后句推到 330 与 329；'
      '`now.html` 四张卡从 329–326 换到 330–327，台账句换到 `round-330.md` / 二百九十五份 / 一百八十一条 / 134,367 字节 / 第 330 行；'
      '`index.html` 的 `Latest` 补 R330 一段、末句改指 `round-330`。')
P2 = ('索引两页这一轮也接上第 330 行：补记页 132,917 → 134,367、主索引 140,835 → 141,870（`17fa184`）。'
      '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')
assert L[-1] == "" and L[-2].startswith("索引两页这一轮也接上第 329 行")
L = L[:-1] + ["", P1, "", P2, ""]
out = "\n".join(L)
assert out.count("421,498") == 1
assert out.count("Round 331") == 1
assert out.endswith("\n")

# ---------------- site-nav-audit.md ----------------
q = ROOT / "docs/site-nav-audit.md"
n = q.read_text()
assert len(n.encode()) == 44851, len(n.encode())
N = n.split("\n")
assert N[10].startswith("| `index.html` | 46,375 | 16 |")
N[10] = N[10].replace("| `index.html` | 46,375 |", "| `index.html` | 47,021 |")
assert N[17].startswith("| `map.html` | 113,378 | 12 |")
assert N[17].count("，R330 补第 329 行） |") == 1
N[17] = (N[17].replace("| `map.html` | 113,378 |", "| `map.html` | 114,421 |")
         .replace("，R330 补第 329 行） |", "，R330 补第 329 行，R331 补第 330 行） |"))
assert N[20].startswith("| `now.html` | 22,058 | 11 |")
N[20] = N[20].replace("| `now.html` | 22,058 |", "| `now.html` | 22,122 |")

assert N[55].count("R330 复算 419,745。") == 1
N[55] = N[55].replace("R330 复算 419,745。", "R330 复算 419,745。R331 复算 421,498。")

P5 = ('Round 331 三页一笔、两仓次序照旧：`map.html` 接上第 330 行（新行 974 字节，两段表后句各续 34 字节），'
      '`now.html` 四张卡从 329–326 换到 330–327、新卡 588 换掉 326 那行 527、台账句换到 `round-330.md` / 二百九十五份 / 一百八十一条 / 134,367 字节 / 第 330 行，'
      '`index.html` 的 `Latest` 补 R330 一段、末句改指 `round-330`；三页 181,811 → 183,564。'
      '这一轮的常数换了一处来源：以 `<tr><td>` 开头的行从上一轮二百一十六处变成二百一十七处，插行后二百一十八处，照抄就红。'
      '两支载荷的体积都与本机稿对过，索引那支 `cmp` 全等、站点那支体积也全等。')
assert N[-1] == "" and N[-2].startswith("Round 330 三页一笔")
N = N[:-1] + ["", P5, ""]
out2 = "\n".join(N)
assert out2.count("421,498") == 1
assert out2.count("Round 331") == 1
assert out2.endswith("\n")

print("reading-map", len(s.encode()), "->", len(out.encode()), "d", len(out.encode()) - len(s.encode()))
print("site-nav", len(n.encode()), "->", len(out2.encode()), "d", len(out2.encode()) - len(n.encode()))
print("P1", len(P1.encode()), "P2", len(P2.encode()), "P5", len(P5.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
