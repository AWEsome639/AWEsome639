import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

TAILA = "四份描述型台账这一轮收口到 404,914：核对单 54,739 → 55,805、短链总账 43,383 → 44,223（`b173e7c`）、本页与导航审计随之换数。这一轮把 `map.html` 那两段「表已排到第 N 行」一起推到 320 与 319 —— 差一轮的缺口仍在，只是没再扩大；要收口得整段重写成一段，不是每轮各续一句。"

TAILB = "索引两页也在这一轮接上第 320 行：补记页 118,468 → 120,107、主索引 128,145 → 129,354（`a0f66ca`）；站点三页 103,742 → 104,685 / 21,787 → 21,795 / 39,831 → 40,434（`86d0593`），十六页合计到 404,914。两条新行写的都是 R320 那一轮的账：六笔数据、两仓、四份台账加一份建档。"

BULLET = "- R321（2027-01-01）：`map.html` 轮次表接上第 320 行、到 104,685（新行 874 字节），两段「表已排到第 N 行」一起推 —— 上一段到第 320 行并在串尾续「第 320 行是 Round 321 补的」、下一段到第 319 行并续「第 319 行是 Round 320 补的」，各 34 字节；`now.html` 四卡换 316–319、新卡 484 换掉 316 那行 473，台账句换到 `round-320.md` / 二百八十五份 / 一百七十一条 / 120,107 字节 / 第 320 行，到 21,795；`index.html` 的 `Latest` 补 R320 一段、到 40,434、末句改指 `round-320`，三页合计 403,360 → 404,914。这一轮核到的是同一格里两种时态：行写上一轮的账，数字写这一轮的字节，别混。"

# ---- 阅读地图 ----
mp = ROOT / "docs/reading-map.md"
M0 = mp.read_text()
ML = M0.split("\n")
assert "（Round 320）" in ML[4]
ML[4] = ML[4].replace("（Round 320）", "（Round 321）", 1)
assert ML[12].startswith("| 首页 | `index.html` | 39,831 | `a317df6` |")
assert ML[19].startswith("| Map | `map.html` | 103,742 | `a317df6` |")
assert ML[20].startswith("| Now | `now.html` | 21,787 | `a317df6` |")
ML[12] = ML[12].replace("| 39,831 | `a317df6` |", "| 40,434 | `86d0593` |", 1)
ML[19] = ML[19].replace("| 103,742 | `a317df6` |", "| 104,685 | `86d0593` |", 1)
ML[20] = ML[20].replace("| 21,787 | `a317df6` |", "| 21,795 | `86d0593` |", 1)
assert "128,145 字节" in ML[50] and "止于第 319 行" in ML[50]
ML[50] = ML[50].replace("128,145 字节", "129,354 字节", 1).replace("止于第 319 行", "止于第 320 行", 1)
assert "118,468 字节" in ML[51] and "一百七十条" in ML[51] and "数据 153–319" in ML[51]
ML[51] = ML[51].replace("118,468 字节", "120,107 字节", 1)
ML[51] = ML[51].replace("一百七十条", "一百七十一条", 1)
ML[51] = ML[51].replace("数据 153–319", "数据 153–320", 1)
assert ML[52].count("表体止于第 319 行") == 1
ML[52] = ML[52].replace("表体止于第 319 行", "表体止于第 320 行", 1)
assert ML[54].count("`docs/publish-checks.md`（54,739 字节）") == 1
assert ML[54].count("`docs/shortlink-inventory.md`（43,383 字节）") == 1
ML[54] = ML[54].replace("（54,739 字节）", "（55,805 字节）", 1)
ML[54] = ML[54].replace("（43,383 字节）", "（44,223 字节）", 1)
while ML and ML[-1] == "":
    ML = ML[:-1]
ML.append("")
ML.append(TAILA)
ML.append("")
ML.append(TAILB)
ML.append("")
M1 = "\n".join(ML)
assert M1.count("（55,805 字节）") == 1 and M1.count("（44,223 字节）") == 1
assert M1.count("`86d0593`") == 4
assert M1.count("止于第 320 行") == 2

# ---- 导航审计 ----
ap = ROOT / "docs/site-nav-audit.md"
A0 = ap.read_text()
AL = A0.split("\n")
assert AL[10].startswith("| `index.html` | 39,831 |")
assert AL[17].startswith("| `map.html` | 103,742 |")
assert AL[20].startswith("| `now.html` | 21,787 |")
AL[10] = AL[10].replace("| 39,831 |", "| 40,434 |", 1)
AL[17] = AL[17].replace("| 103,742 |", "| 104,685 |", 1)
AL[20] = AL[20].replace("| 21,787 |", "| 21,795 |", 1)
assert AL[17].count("R320 补第 319 行）") == 1
AL[17] = AL[17].replace("R320 补第 319 行）", "R320 补第 319 行，R321 补第 320 行）", 1)
assert AL[55].endswith("R320 复算 403,360。")
AL[55] = AL[55] + "R321 复算 404,914。"
while AL and AL[-1] == "":
    AL = AL[:-1]
AL.append("")
AL.append(BULLET)
AL.append("")
A1 = "\n".join(AL)
assert A1.count("R321 复算 404,914。") == 1
assert A1.count("| 40,434 |") == 1
assert A1.count(BULLET) == 1

print("reading-map", len(M0.encode()), "->", len(M1.encode()))
print("nav-audit", len(A0.encode()), "->", len(A1.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

mp.write_text(M1)
ap.write_text(A1)
print("written")
