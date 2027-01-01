
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = """站点三页这一轮到 111,286 / 21,918 / 44,910（`eda4410`），十六页合计 416,048。`map.html` 接上第 327 行、两段表后句推到 327 与 326；`now.html` 四张卡从 323–326 换到 324–327，台账句换到 `round-327.md` / 二百九十二份 / 一百七十八条 / 129,878 字节 / 第 327 行；`index.html` 的 `Latest` 补 R327 一段、末句改指 `round-327`。"""

P2 = """索引两页这一轮也接上第 327 行：补记页 128,331 → 129,878、主索引 136,983 → 138,366（`04cc716`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。"""

a = ROOT / "docs/reading-map.md"
sa = a.read_text(encoding="utf-8")
L = sa.split("\n")
assert L[4].startswith("表里的字节数是 2027-01-01 当轮（Round 327）"), L[4][:40]
L[4] = "表里的字节数是 2027-01-01 当轮（Round 328）的 `wc -c` 实测值，改动前又量了一遍。它会随改动变，别拿它当固定事实引用；要准数就 `wc -c` 现量。"

for row, old, new in [
    (12, "| 首页 | `index.html` | 44,137 | `ad5cc82` |", "| 首页 | `index.html` | 44,910 | `eda4410` |"),
    (19, "| Map | `map.html` | 110,240 | `ad5cc82` |", "| Map | `map.html` | 111,286 | `eda4410` |"),
    (20, "| Now | `now.html` | 21,856 | `ad5cc82` |", "| Now | `now.html` | 21,918 | `eda4410` |"),
]:
    assert L[row].startswith(old), (row, L[row][:60])
    L[row] = new + L[row][len(old):]

assert L[50].startswith("| 主索引 | 同仓 `docs/rounds/README.md` | 136,983 字节 | 一轮一行，表体止于第 326 行 |")
L[50] = "| 主索引 | 同仓 `docs/rounds/README.md` | 138,366 字节 | 一轮一行，表体止于第 327 行 |"
assert L[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 128,331 字节，表行一百七十七条（含表头两行，数据 153–326")
L[51] = L[51].replace("128,331 字节", "129,878 字节").replace("一百七十七条", "一百七十八条").replace("数据 153–326", "数据 153–327")
assert L[52].startswith("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 326 行 |")
L[52] = L[52].replace("表体止于第 326 行", "表体止于第 327 行")

assert L[54].count("62,437 字节") == 1 and L[54].count("49,077 字节") == 1
L[54] = L[54].replace("62,437 字节", "63,669 字节").replace("49,077 字节", "49,595 字节")

out_a = "\n".join(L).rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n"
assert out_a.count("| 首页 | `index.html` | 44,910 | `eda4410` |") == 1
assert out_a.count("| Map | `map.html` | 111,286 | `eda4410` |") == 1
assert out_a.count("| Now | `now.html` | 21,918 | `eda4410` |") == 1
assert out_a.count("416,048") == 1

b = ROOT / "docs/site-nav-audit.md"
sb = b.read_text(encoding="utf-8")
M = sb.split("\n")
assert M[10] == "| `index.html` | 44,137 | 16 | — |", M[10]
M[10] = "| `index.html` | 44,910 | 16 | — |"
assert M[17].startswith("| `map.html` | 110,240 | 12 |"), M[17][:50]
assert M[17].count("，R327 补第 326 行") == 1, M[17][-40:]
M[17] = M[17].replace("| `map.html` | 110,240 | 12 |", "| `map.html` | 111,286 | 12 |").replace(
    "，R327 补第 326 行", "，R327 补第 326 行，R328 补第 327 行")
assert M[20] == "| `now.html` | 21,856 | 11 | — （首页写作 `./`） |", M[20]
M[20] = "| `now.html` | 21,918 | 11 | — （首页写作 `./`） |"

assert M[55].endswith("R327 复算 414,167。"), M[55][-50:]
M[55] = M[55] + "R328 复算 416,048。"

S5 = """Round 328 三页一笔、两仓次序照旧：`map.html` 接上第 327 行（新行 998 字节，两段表后句各续 33 字节左右），`now.html` 四张卡从 323–326 换到 324–327、新卡 528 换掉 323 那行 477、台账句换到 `round-327.md` / 二百九十二份 / 一百七十八条 / 129,878 字节 / 第 327 行，`index.html` 的 `Latest` 补 R327 一段、末句改指 `round-327`；三页 176,233 → 178,114。这一轮 map 页那支载荷在干跑里先撞了一回：带同一样式的段有三处、不止两处，按样式取值会多出一处，得连句里的「表已排到第」一起认。两支载荷的体积都与本机稿对过，一支差在注释、一支 `cmp` 全等。"""
out_b = "\n".join(M).rstrip("\n") + "\n\n" + S5 + "\n"
assert out_b.count("| `map.html` | 111,286 | 12 |") == 1
assert out_b.count("R328 补第 327 行") == 1
assert out_b.count("R328 复算 416,048。") == 1

if os.environ.get("DRY"):
    print("reading-map", len(sa.encode()), "->", len(out_a.encode()))
    print("nav-audit", len(sb.encode()), "->", len(out_b.encode()))
    sys.exit(0)

a.write_text(out_a, encoding="utf-8")
b.write_text(out_b, encoding="utf-8")
print("reading-map", len(out_a.encode()))
print("nav-audit", len(out_b.encode()))
