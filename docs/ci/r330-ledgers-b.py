import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------------- reading-map.md ----------------
p = ROOT / "docs/reading-map.md"
s = p.read_text()
assert len(s.encode()) == 91134, len(s.encode())
L = s.split("\n")
assert L[4].count("Round 329") == 1
L[4] = L[4].replace("Round 329", "Round 330")

for k, old, new in [
    (12, "| 首页 | `index.html` | 45,660 | `a9d1db1` |", "| 首页 | `index.html` | 46,375 | `e41cd78` |"),
    (19, "| Map | `map.html` | 112,332 | `a9d1db1` |", "| Map | `map.html` | 113,378 | `e41cd78` |"),
    (20, "| Now | `now.html` | 21,983 | `a9d1db1` |", "| Now | `now.html` | 22,058 | `e41cd78` |"),
]:
    assert L[k].startswith(old), (k, L[k][:50])
    L[k] = L[k].replace(old, new)

assert L[50].count("139,681 字节") == 1 and L[50].count("表体止于第 328 行") == 1
L[50] = L[50].replace("139,681 字节", "140,835 字节").replace("表体止于第 328 行", "表体止于第 329 行")
assert L[51].count("131,395 字节") == 1 and L[51].count("表行一百七十九条") == 1 and L[51].count("数据 153–328") == 1
L[51] = (L[51].replace("131,395 字节", "132,917 字节")
         .replace("表行一百七十九条", "表行一百八十条")
         .replace("数据 153–328", "数据 153–329"))
assert L[52].count("表体止于第 328 行") == 1
L[52] = L[52].replace("表体止于第 328 行", "表体止于第 329 行")
assert L[54].count("64,709 字节") == 1 and L[54].count("50,104 字节") == 1
L[54] = L[54].replace("64,709 字节", "65,830 字节").replace("50,104 字节", "50,604 字节")

P1 = ('站点三页这一轮到 113,378 / 22,058 / 46,375（`e41cd78`），十六页合计 419,745。'
      '`map.html` 接上第 329 行、两段表后句推到 329 与 328；'
      '`now.html` 四张卡从 325–328 换到 326–329，台账句换到 `round-329.md` / 二百九十四份 / 一百八十条 / 132,917 字节 / 第 329 行；'
      '`index.html` 的 `Latest` 补 R329 一段、末句改指 `round-329`。')
P2 = ('索引两页这一轮也接上第 329 行：补记页 131,395 → 132,917、主索引 139,681 → 140,835（`d0c64d4`）。'
      '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')
assert L[-1] == "" and L[-2].startswith("索引两页这一轮也接上第 328 行")
L = L[:-1] + ["", P1, "", P2, ""]
out = "\n".join(L)
assert out.count("419,745") == 1
assert out.count("Round 330") == 1
assert out.endswith("\n")

# ---------------- site-nav-audit.md ----------------
q = ROOT / "docs/site-nav-audit.md"
n = q.read_text()
assert len(n.encode()) == 44056, len(n.encode())
N = n.split("\n")
assert N[10].startswith("| `index.html` | 45,660 | 16 |")
N[10] = N[10].replace("| `index.html` | 45,660 |", "| `index.html` | 46,375 |")
assert N[17].startswith("| `map.html` | 112,332 | 12 |")
assert N[17].count("，R329 补第 328 行） |") == 1
N[17] = (N[17].replace("| `map.html` | 112,332 |", "| `map.html` | 113,378 |")
         .replace("，R329 补第 328 行） |", "，R329 补第 328 行，R330 补第 329 行） |"))
assert N[20].startswith("| `now.html` | 21,983 | 11 |")
N[20] = N[20].replace("| `now.html` | 21,983 |", "| `now.html` | 22,058 |")

assert N[55].count("R329 复算 417,909。") == 1
N[55] = N[55].replace("R329 复算 417,909。", "R329 复算 417,909。R330 复算 419,745。")

P5 = ('Round 330 三页一笔、两仓次序照旧：`map.html` 接上第 329 行（新行 977 字节，两段表后句各续 34 字节），'
      '`now.html` 四张卡从 325–328 换到 326–329、新卡 582 换掉 325 那行 504、台账句换到 `round-329.md` / 二百九十四份 / 一百八十条 / 132,917 字节 / 第 329 行，'
      '`index.html` 的 `Latest` 补 R329 一段、末句改指 `round-329`；三页 179,975 → 181,811。'
      '这一轮的判据换到断言上：`map.html` 以 `<tr><td>` 开头的行全页 216 处、不止那张表那么些行，按表行数写必红；`index.html` 改指之后新档案名在整页两处。'
      '两支载荷的体积都与本机稿对过，索引那支 `cmp` 全等、站点那支体积差在注释上、行为一致。')
assert N[-1] == "" and N[-2].startswith("Round 329 三页一笔")
N = N[:-1] + ["", P5, ""]
out2 = "\n".join(N)
assert out2.count("419,745") == 1
assert out2.count("Round 330") == 1
assert out2.endswith("\n")

print("reading-map", len(s.encode()), "->", len(out.encode()), "d", len(out.encode()) - len(s.encode()))
print("site-nav", len(n.encode()), "->", len(out2.encode()), "d", len(out2.encode()) - len(n.encode()))
print("P1", len(P1.encode()), "P2", len(P2.encode()), "P5", len(P5.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
