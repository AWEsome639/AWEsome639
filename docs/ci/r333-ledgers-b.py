import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- reading-map.md ----------
p1 = ROOT / "docs/reading-map.md"
s1 = p1.read_text()
assert len(s1.encode()) == 93093, len(s1.encode())
L = s1.split("\n")
assert L[4].count("（Round 332）") == 1
L[4] = L[4].replace("（Round 332）", "（Round 333）")

for idx, old, new in [
    (12, "| 首页 | `index.html` | 47,660 | `7a3814c` |", "| 首页 | `index.html` | 48,364 | `cf29b36` |"),
    (19, "| Map | `map.html` | 115,401 | `7a3814c` |", "| Map | `map.html` | 116,384 | `cf29b36` |"),
    (20, "| Now | `now.html` | 22,148 | `7a3814c` |", "| Now | `now.html` | 22,175 | `cf29b36` |"),
]:
    assert L[idx].startswith(old), (idx, L[idx][:60])
    L[idx] = L[idx].replace(old, new)

assert L[50] == "| 主索引 | 同仓 `docs/rounds/README.md` | 142,543 字节 | 一轮一行，表体止于第 331 行 |"
L[50] = "| 主索引 | 同仓 `docs/rounds/README.md` | 143,676 字节 | 一轮一行，表体止于第 332 行 |"

assert L[51].count("135,882 字节") == 1
assert L[51].count("一百八十二条") == 1
assert L[51].count("数据 153–331") == 1
L[51] = L[51].replace("135,882 字节", "137,050 字节")
L[51] = L[51].replace("一百八十二条", "一百八十三条")
L[51] = L[51].replace("数据 153–331", "数据 153–332")

assert L[52] == "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 331 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |"
L[52] = L[52].replace("表体止于第 331 行", "表体止于第 332 行")

assert L[54].count("68,223 字节") == 1
assert L[54].count("51,607 字节") == 1
L[54] = L[54].replace("68,223 字节", "69,261 字节").replace("51,607 字节", "52,050 字节")

P1 = (
    "站点三页这一轮到 116,384 / 22,175 / 48,364（`cf29b36`），十六页合计 424,857。"
    "`map.html` 接上第 332 行、两段表后句推到 332 与 331；"
    "`now.html` 四张卡从 331–328 换到 332–329，台账句换到 `round-332.md` / 二百九十七份 / 一百八十三条 / 137,050 字节 / 第 332 行；"
    "`index.html` 的 `Latest` 补 R332 一段并改指 `round-332`。"
)
P2 = (
    "索引两页这一轮也接上第 332 行：补记页 135,882 → 137,050、主索引 142,543 → 143,676（`c35aa70`）。"
    "主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。"
)
assert L[-1] == ""
L = L[:-1] + ["", P1, "", P2, ""]
o1 = "\n".join(L)
assert o1.count("`7a3814c`") == 1
assert o1.count("`cf29b36`") == 4
assert o1.count("143,676") == 2
assert o1.endswith("\n")

# ---------- site-nav-audit.md ----------
p2 = ROOT / "docs/site-nav-audit.md"
s2 = p2.read_text()
assert len(s2.encode()) == 46422, len(s2.encode())
N = s2.split("\n")
assert N[10] == "| `index.html` | 47,660 | 16 | — |"
N[10] = "| `index.html` | 48,364 | 16 | — |"

assert N[17].startswith("| `map.html` | 115,401 | 12 | — （R273 补 271、272 两行，")
assert N[17].count("R332 补第 331 行） |") == 1
N[17] = N[17].replace("| `map.html` | 115,401 | 12 |", "| `map.html` | 116,384 | 12 |")
N[17] = N[17].replace("R332 补第 331 行） |", "R332 补第 331 行，R333 补第 332 行） |")

assert N[20] == "| `now.html` | 22,148 | 11 | — （首页写作 `./`） |"
N[20] = "| `now.html` | 22,175 | 11 | — （首页写作 `./`） |"

assert N[55].count("R331 复算 421,498。R332 复算 423,143。") == 1
assert N[55].endswith("R332 复算 423,143。")
N[55] = N[55] + "R333 复算 424,857。"

P5 = (
    "Round 333 三页一笔、两仓次序照旧：`map.html` 接上第 332 行（新行 914 字节，两段表后句各续 34 字节），"
    "`now.html` 四张卡从 331–328 换到 332–329、新卡 572 换掉 328 那行 539、台账句换到 `round-332.md` / "
    "二百九十七份 / 一百八十三条 / 137,050 字节 / 第 332 行，`index.html` 的 `Latest` 补 R332 一段、末句改指 `round-332`；"
    "三页 185,209 → 186,923。这一轮的两把尺：`map.html` 里以 `<tr><td>` 开头的行按行首数从 219 到 220，"
    "同一串当子串数从 343 到 344；`now.html` 删掉 328 那张后 `round-328.md` 全页归零，"
    "`index.html` 末行改指后 `round-331` 也归零（上一轮那两处正是末行里的 `href` 与链接文字）。"
)
assert N[-1] == ""
N = N[:-1] + ["", P5, ""]
o2 = "\n".join(N)
assert o2.count("424,857") == 1
assert o2.count("116,384") == 1
assert o2.count("115,401") == 0 and o2.count("47,660") == 0 and o2.count("22,148") == 0
assert o2.endswith("\n")

print("reading-map", len(s1.encode()), "->", len(o1.encode()), len(P1.encode()), len(P2.encode()))
print("site-nav", len(s2.encode()), "->", len(o2.encode()), len(P5.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(o1)
p2.write_text(o2)
