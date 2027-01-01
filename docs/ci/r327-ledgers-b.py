import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = """站点三页这一轮到 110,240 / 21,856 / 44,137（`ad5cc82`），十六页合计 414,167。`map.html` 接上第 326 行、两段表后句推到 326 与 325；`now.html` 四张卡从 322–325 换到 323–326，台账句换到 `round-326.md` / 二百九十一份 / 一百七十七条 / 128,331 字节 / 第 326 行；`index.html` 的 `Latest` 补 R326 一段、末句改指 `round-326`。"""

P2 = """索引两页这一轮也接上第 326 行：补记页 125,457 → 128,331、主索引 134,607 → 136,983（`1215a28`）。主索引那一行末尾还多挂了一句指路的，将 Round 326 新开的 `sums-audit.md` 一并写进那一行，读者从索引页就能拐到对账页去。"""

a = ROOT / "docs/reading-map.md"
sa = a.read_text(encoding="utf-8")
L = sa.split("\n")
assert L[4].startswith("表里的字节数是 2027-01-01 当轮（Round 326）"), L[4][:40]
L[4] = "表里的字节数是 2027-01-01 当轮（Round 327）的 `wc -c` 实测值，改动前又量了一遍。它会随改动变，别拿它当固定事实引用；要准数就 `wc -c` 现量。"

for row, old, new in [
    (12, "| 首页 | `index.html` | 43,620 | `f206145` |", "| 首页 | `index.html` | 44,137 | `ad5cc82` |"),
    (19, "| Map | `map.html` | 109,173 | `f206145` |", "| Map | `map.html` | 110,240 | `ad5cc82` |"),
    (20, "| Now | `now.html` | 21,803 | `f206145` |", "| Now | `now.html` | 21,856 | `ad5cc82` |"),
]:
    assert L[row].startswith(old), (row, L[row][:60])
    L[row] = new + L[row][len(old):]

assert L[50].startswith("| 主索引 | 同仓 `docs/rounds/README.md` | 135,580 字节 | 一轮一行，表体止于第 325 行 |")
L[50] = "| 主索引 | 同仓 `docs/rounds/README.md` | 136,983 字节 | 一轮一行，表体止于第 326 行 |"
assert L[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 126,814 字节，表行一百七十六条（含表头两行，数据 153–325")
L[51] = L[51].replace("126,814 字节", "128,331 字节").replace("一百七十六条", "一百七十七条").replace("数据 153–325", "数据 153–326")
assert L[52].startswith("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 325 行 |")
L[52] = L[52].replace("表体止于第 325 行", "表体止于第 326 行")

assert L[54].count("61,132 字节") == 1 and L[54].count("48,503 字节") == 1
L[54] = L[54].replace("61,132 字节", "62,437 字节").replace("48,503 字节", "49,077 字节")

out_a = "\n".join(L).rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n"
assert out_a.count("| 首页 | `index.html` | 44,137 | `ad5cc82` |") == 1
assert out_a.count("| Map | `map.html` | 110,240 | `ad5cc82` |") == 1
assert out_a.count("| Now | `now.html` | 21,856 | `ad5cc82` |") == 1
assert out_a.count("414,167") == 1

b = ROOT / "docs/site-nav-audit.md"
sb = b.read_text(encoding="utf-8")
M = sb.split("\n")
assert M[10] == "| `index.html` | 43,620 | 16 | — |", M[10]
M[10] = "| `index.html` | 44,137 | 16 | — |"
assert M[17].startswith("| `map.html` | 109,173 | 12 |"), M[17][:50]
assert M[17].count("，R326 补第 325 行") == 1, M[17][-40:]
M[17] = M[17].replace("| `map.html` | 109,173 | 12 |", "| `map.html` | 110,240 | 12 |").replace(
    "，R326 补第 325 行", "，R326 补第 325 行，R327 补第 326 行")
assert M[20] == "| `now.html` | 21,803 | 11 | — （首页写作 `./`） |", M[20]
M[20] = "| `now.html` | 21,856 | 11 | — （首页写作 `./`） |"

assert M[55].endswith("R326 复算 412,530（R320 起五轮账面各高六十六字节，已按逐页现量订正）。"), M[55][-50:]
M[55] = M[55] + "R327 复算 414,167。"

S5 = """Round 327 三页一笔、两仓次序照旧：`map.html` 接上第 326 行（新行 999 字节，两段表后句各续 34 字节），`now.html` 四张卡从 322–325 换到 323–326、新卡 527 换掉 322 那行 477、台账句换到 `round-326.md` / 二百九十一份 / 一百七十七条 / 128,331 字节 / 第 326 行，`index.html` 的 `Latest` 补 R326 一段、末句改指 `round-326`；三页 174,596 → 176,233。这一轮两支载荷的体积都与本机稿对过：索引那支推上去少了注释、行为一致，站点那支 `cmp` 全等，四支一次落定。"""
out_b = "\n".join(M).rstrip("\n") + "\n\n" + S5 + "\n"
assert out_b.count("| `map.html` | 110,240 | 12 |") == 1
assert out_b.count("R327 补第 326 行") == 1
assert out_b.count("R327 复算 414,167。") == 1

if os.environ.get("DRY"):
    print("reading-map", len(sa.encode()), "->", len(out_a.encode()))
    print("nav-audit", len(sb.encode()), "->", len(out_b.encode()))
    sys.exit(0)

a.write_text(out_a, encoding="utf-8")
b.write_text(out_b, encoding="utf-8")
print("reading-map", len(out_a.encode()))
print("nav-audit", len(out_b.encode()))
