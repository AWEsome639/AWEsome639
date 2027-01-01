import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent


def sub(s, pairs):
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    return s


P = ROOT / "docs/reading-map.md"
s = P.read_text()
assert len(s.encode()) == 93741, len(s.encode())
L = s.split("\n")
assert L[4].count("Round 333") == 1
L[4] = L[4].replace("Round 333", "Round 334")
L[12] = sub(L[12], [("| `index.html` | 48,364 | `cf29b36` |", "| `index.html` | 49,012 | `94ffe3d` |")])
L[19] = sub(L[19], [("| `map.html` | 116,384 | `cf29b36` |", "| `map.html` | 117,367 | `94ffe3d` |")])
L[20] = sub(L[20], [("| `now.html` | 22,175 | `cf29b36` |", "| `now.html` | 22,160 | `94ffe3d` |")])
L[50] = sub(L[50], [("143,676 字节", "144,878 字节"), ("止于第 332 行", "止于第 333 行")])
L[51] = sub(L[51], [("137,050 字节", "138,218 字节"), ("一百八十三条", "一百八十四条"), ("数据 153–332", "数据 153–333")])
L[52] = sub(L[52], [("表体止于第 332 行", "表体止于第 333 行")])
L[54] = sub(L[54], [("（69,261 字节）", "（70,547 字节）"), ("（52,050 字节）", "（52,557 字节）")])
PS = (
    "站点三页这一轮到 117,367 / 22,160 / 49,012（`94ffe3d`），十六页合计 426,473。"
    "`map.html` 接上第 333 行、两段表后句推到 333 与 332；`now.html` 四张卡从 332–329 换到 333–330，"
    "台账句换到 `round-333.md` / 二百九十八份 / 一百八十四条 / 138,218 字节 / 第 333 行；`index.html` 的 `Latest` 补 R333 一段并改指 `round-333`。"
)
PI = (
    "索引两页这一轮也接上第 333 行：补记页 137,050 → 138,218、主索引 143,676 → 144,878（`adb339e`）。"
    "主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。"
)
L = L[:-1] + ["", PS, "", PI, ""]
out = "\n".join(L)
assert out.count("94ffe3d") == 3
assert out.count("426,473") == 1
print("reading-map", len(s.encode()), "->", len(out.encode()))

Q = ROOT / "docs/site-nav-audit.md"
t = Q.read_text()
assert len(t.encode()) == 47210, len(t.encode())
N = t.split("\n")
N[10] = sub(N[10], [("| `index.html` | 48,364 | 16 | — |", "| `index.html` | 49,012 | 16 | — |")])
N[17] = sub(N[17], [("| `map.html` | 116,384 | 12 |", "| `map.html` | 117,367 | 12 |"),
                   ("，R333 补第 332 行） |", "，R333 补第 332 行，R334 补第 333 行） |")])
N[20] = sub(N[20], [("| `now.html` | 22,175 | 11 |", "| `now.html` | 22,160 | 11 |")])
N[55] = sub(N[55], [("R333 复算 424,857。", "R333 复算 424,857。R334 复算 426,473。")])
P5 = (
    "Round 334 三页一笔、两仓次序照旧：`map.html` 接上第 333 行（新行 914 字节，两段表后句各续 34 字节），"
    "`now.html` 四张卡从 332–329 换到 333–330、新卡 561 换掉 329 那行 582、台账句换到 `round-333.md` / 二百九十八份 / 一百八十四条 / 138,218 字节 / 第 333 行，"
    "`index.html` 的 `Latest` 补 R333 一段、末句改指 `round-333`；三页 186,923 → 188,539。这一轮的两把尺：以 `<tr><td>` 开头的行按行首数从 220 到 221，"
    "同一串当子串数从 344 到 345；`now.html` 删掉 329 那张后 `round-329.md` 全页归零，`index.html` 末行改指后 `round-332` 也归零。"
)
N = N[:-1] + ["", P5, ""]
out2 = "\n".join(N)
assert out2.count("R334 复算 426,473。") == 1
assert out2.count("R334 补第 333 行") == 1
print("site-nav-audit", len(t.encode()), "->", len(out2.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

P.write_text(out)
Q.write_text(out2)
