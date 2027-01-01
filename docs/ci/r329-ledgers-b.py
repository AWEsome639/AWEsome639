import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

P1 = "站点三页这一轮到 112,332 / 21,983 / 45,660（`a9d1db1`），十六页合计 417,909。`map.html` 接上第 328 行、两段表后句推到 328 与 327；`now.html` 四张卡从 324–327 换到 325–328，台账句换到 `round-328.md` / 二百九十三份 / 一百七十九条 / 131,395 字节 / 第 328 行；`index.html` 的 `Latest` 补 R328 一段、末句改指 `round-328`。"
P2 = "索引两页这一轮也接上第 328 行：补记页 129,878 → 131,395、主索引 138,366 → 139,681（`166d6bd`）。主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。"
P5 = "Round 329 三页一笔、两仓次序照旧：`map.html` 接上第 328 行（新行 977 字节，两段表后句各续 34 字节），`now.html` 四张卡从 324–327 换到 325–328、新卡 539 换掉 324 那行 474、台账句换到 `round-328.md` / 二百九十三份 / 一百七十九条 / 131,395 字节 / 第 328 行，`index.html` 的 `Latest` 补 R328 一段、末句改指 `round-328`；三页 178,114 → 179,975。这一轮将上一轮那条三处段的判据又用了一遍，取段仍按句里的「表已排到第」认；两支载荷的体积都与本机稿对过，索引那支 `cmp` 全等、站点那支 `cmp` 也全等。"

# ---- reading-map.md
p1 = ROOT / "docs/reading-map.md"
s1 = p1.read_text()
assert len(s1.encode()) == 90480, len(s1.encode())
L = s1.split("\n")
assert "（Round 328）" in L[4] and L[4].count("Round 328") == 1
assert L[12].startswith("| 首页 | `index.html` | 44,910 | `eda4410` |")
assert L[19].startswith("| Map | `map.html` | 111,286 | `eda4410` |")
assert L[20].startswith("| Now | `now.html` | 21,918 | `eda4410` |")
assert L[50].startswith("| 主索引 | 同仓 `docs/rounds/README.md` | 138,366 字节 | 一轮一行，表体止于第 327 行 |")
assert "129,878 字节，表行一百七十八条（含表头两行，数据 153–327" in L[51]
assert L[52].startswith("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 327 行 |")
assert L[54].count("63,669") == 1 and L[54].count("49,595") == 1
L[4] = L[4].replace("（Round 328）", "（Round 329）", 1)
L[12] = L[12].replace("44,910", "45,660", 1).replace("`eda4410`", "`a9d1db1`", 1)
L[19] = L[19].replace("111,286", "112,332", 1).replace("`eda4410`", "`a9d1db1`", 1)
L[20] = L[20].replace("21,918", "21,983", 1).replace("`eda4410`", "`a9d1db1`", 1)
L[50] = L[50].replace("138,366", "139,681", 1).replace("止于第 327 行", "止于第 328 行", 1)
L[51] = L[51].replace("129,878", "131,395", 1).replace("一百七十八条", "一百七十九条", 1).replace("153–327", "153–328", 1)
L[52] = L[52].replace("止于第 327 行", "止于第 328 行", 1)
L[54] = L[54].replace("63,669", "64,709", 1).replace("49,595", "50,104", 1)
assert L[-1] == ""
assert L[-2].startswith("索引两页这一轮也接上第 327 行")
L = L[:-1] + ["", P1, "", P2, ""]
out1 = "\n".join(L)
assert out1.count("Round 329") == 1
assert out1.count("417,909") == 1
assert out1.count("`a9d1db1`") == 4
assert out1.count("`166d6bd`") == 1
assert out1.count("153–328") == 1
assert out1.count("64,709") == 1 and out1.count("50,104") == 1
assert out1.endswith("对账页去。\n")

# ---- site-nav-audit.md
p2 = ROOT / "docs/site-nav-audit.md"
s2 = p2.read_text()
assert len(s2.encode()) == 43367, len(s2.encode())
N = s2.split("\n")
assert N[10] == "| `index.html` | 44,910 | 16 | — |"
assert N[17].startswith("| `map.html` | 111,286 | 12 | — （R273 补 271、272 两行")
assert N[17].endswith("R328 补第 327 行） |")
assert N[20] == "| `now.html` | 21,918 | 11 | — （首页写作 `./`） |"
assert N[55].endswith("R328 复算 416,048。")
assert N[-1] == ""
assert N[-2].startswith("Round 328 三页一笔、两仓次序照旧")
N[10] = "| `index.html` | 45,660 | 16 | — |"
N[17] = N[17].replace("111,286", "112,332", 1)
N[17] = N[17].replace("R328 补第 327 行）", "R328 补第 327 行，R329 补第 328 行）", 1)
N[20] = "| `now.html` | 21,983 | 11 | — （首页写作 `./`） |"
N[55] = N[55] + "R329 复算 417,909。"
N = N[:-1] + ["", P5, ""]
out2 = "\n".join(N)
assert out2.count("Round 329") == 1
assert out2.count("R329 补第 328 行") == 1
assert out2.count("R329 复算 417,909。") == 1
assert out2.count("416,048") == 1
assert out2.endswith("`cmp` 也全等。\n")

print("reading-map", len(s1.encode()), "->", len(out1.encode()), "delta", len(out1.encode()) - len(s1.encode()))
print("nav-audit", len(s2.encode()), "->", len(out2.encode()), "delta", len(out2.encode()) - len(s2.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(out1)
p2.write_text(out2)
