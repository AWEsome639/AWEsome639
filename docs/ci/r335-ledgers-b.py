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
assert len(s.encode()) == 94389, len(s.encode())
L = s.split("\n")
L[4] = sub(L[4], [("Right", "Right")]) if False else L[4].replace("Round 334", "Round 335")
assert "Round 335" in L[4]
L[12] = sub(L[12], [("| `index.html` | 49,012 | `94ffe3d` |", "| `index.html` | 49,723 | `8d90b1f` |")])
L[19] = sub(L[19], [("| `map.html` | 117,367 | `94ffe3d` |", "| `map.html` | 118,344 | `8d90b1f` |")])
L[20] = sub(L[20], [("| `now.html` | 22,160 | `94ffe3d` |", "| `now.html` | 22,121 | `8d90b1f` |")])
L[50] = sub(L[50], [("144,878 字节", "146,012 字节"), ("止于第 333 行", "止于第 334 行")])
L[51] = sub(L[51], [("138,218 字节", "139,401 字节"), ("一百八十四条", "一百八十五条"), ("数据 153–333", "数据 153–334")])
L[52] = sub(L[52], [("表体止于第 333 行", "表体止于第 334 行")])
L[54] = sub(L[54], [("（70,547 字节）", "（71,881 字节）"), ("（52,557 字节）", "（53,155 字节）")])
PS = (
    "站点三页这一轮到 118,344 / 22,121 / 49,723（`8d90b1f`），十六页合计 428,122。"
    "`map.html` 接上第 334 行、两段表后句推到 334 与 333，并将第 333 行台账句的份数与字节改回一百八十三 / 137,050；"
    "`now.html` 四张卡从 333–330 换到 334–331，台账句换到 `round-334.md` / 二百九十九份 / 一百八十五条 / 139,401 字节 / 第 334 行；"
    "`index.html` 的 `Latest` 补 R334 一段并改指 `round-334`。"
)
PI = (
    "索引两页这一轮也接上第 334 行：补记页 138,218 → 139,401、主索引 144,878 → 146,012（`d097095`）。"
    "主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。"
)
L = L[:-1] + ["", PS, "", PI, ""]
out = "\n".join(L)
print("rm sha", out.count("8d90b1f"), "d097095", out.count("d097095"), "428122", out.count("428,122"))
assert out.count("8d90b1f") == 4, out.count("8d90b1f")
assert out.count("d097095") == 1
assert out.count("428,122") == 1
print("reading-map", len(s.encode()), "->", len(out.encode()))

Q = ROOT / "docs/site-nav-audit.md"
t = Q.read_text()
assert len(t.encode()) == 47919, len(t.encode())
N = t.split("\n")
N[10] = sub(N[10], [("| `index.html` | 49,012 | 16 | — |", "| `index.html` | 49,723 | 16 | — |")])
N[17] = sub(N[17], [("| `map.html` | 117,367 | 12 |", "| `map.html` | 118,344 | 12 |"),
                   ("，R334 补第 333 行） |", "，R334 补第 333 行，R335 补第 334 行） |")])
N[20] = sub(N[20], [("| `now.html` | 22,160 | 11 |", "| `now.html` | 22,121 | 11 |")])
N[55] = sub(N[55], [("R334 复算 426,473。", "R334 复算 426,473。R335 复算 428,122。")])
P5 = (
    "Round 335 三页一笔、两仓次序照旧：`map.html` 接上第 334 行（新行 914 字节，两段表后句各续 34 字节），并将第 333 行台账句改回一百八十三 / 137,050（短六字节），"
    "`now.html` 四张卡从 333–330 换到 334–331、新卡 552 换掉 330 那行 588、台账句三处替换净长负三，全页到 22,121，"
    "`index.html` 的 `Latest` 补 R334 一段、末句改指 `round-334`；三页 188,539 → 190,188。这一轮的两把尺：以 `<tr><td>` 开头的行按行首数从 221 到 222，"
    "同一串当子串数从 345 到 346；`now.html` 删掉 330 那张后 `round-330.md` 全页归零，`index.html` 末行改指后 `round-333` 也归零、新名恰两处。"
)
N = N[:-1] + ["", P5, ""]
out2 = "\n".join(N)
assert out2.count("R335 复算 428,122。") == 1
assert out2.count("428,122") == 1, out2.count("428,122")
print("site-nav-audit", len(t.encode()), "->", len(out2.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

P.write_text(out)
Q.write_text(out2)
