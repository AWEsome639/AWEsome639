import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- reading-map.md ----------
rm = ROOT / "docs/reading-map.md"
M0 = rm.read_text()
ML = M0.split("\n")
assert M0.count("| `index.html` | 39,254 | `38399b3` |") == 1

def rep(idx, a, b):
    assert ML[idx].count(a) == 1, (idx, a, ML[idx][:120])
    ML[idx] = ML[idx].replace(a, b, 1)

rep(4, "当轮（Round 319）", "当轮（Round 320）")
rep(12, "| `index.html` | 39,254 | `38399b3` |", "| `index.html` | 39,831 | `a317df6` |")
rep(19, "| `map.html` | 102,731 | `38399b3` |", "| `map.html` | 103,742 | `a317df6` |")
rep(20, "| `now.html` | 21,811 | `38399b3` |", "| `now.html` | 21,787 | `a317df6` |")
rep(50, "126,930 字节 | 一轮一行，表体止于第 318 行", "128,145 字节 | 一轮一行，表体止于第 319 行")
rep(51, "116,953 字节，表行一百六十九条（含表头两行，数据 153–318", "118,468 字节，表行一百七十条（含表头两行，数据 153–319")
rep(52, "表体止于第 318 行", "表体止于第 319 行")
# 下面这句的字节数自 R150 前后就没动过，这一轮按今天的真数订正
assert ML[54].count("（30,573 字节）") == 1 and ML[54].count("（28,205 字节）") == 1
ML[54] = ML[54].replace("（30,573 字节）", "（54,739 字节）", 1)
ML[54] = ML[54].replace("（28,205 字节）", "（43,383 字节）", 1)

P_ADD = ("四份描述型台账这一轮收口到 403,360：核对单 53,821 → 54,739、短链总账 42,593 → 43,383（`b8747e5`）、本页与导航审计随之换数。"
         "这一轮另补了 `map.html` 表后那串里一直缺的一句 —— 「第 296 行是 Round 297 补的」直接跳到「第 298 行是 Round 299 补的」，"
         "中间第 297 行（Round 298 补的）漏了几十轮没人回头数，两段各补一句才算连上；顺手将本页上面那句 30,573 与 28,205 的旧数改成今天的真数。\n\n"
         "索引两页也在这一轮接上第 319 行：补记页 116,953 → 118,468、主索引 126,930 → 128,145（`82a7af2`）；"
         "站点三页 102,731 → 103,742 / 21,811 → 21,787 / 39,254 → 39,831（`a317df6`），十六页合计停在 403,360。"
         "两条新行写的都是 R319 那一轮的账：五笔数据、两仓、四份台账加一份建档。")
M1 = "\n".join(ML).rstrip("\n") + "\n\n" + P_ADD + "\n"
assert M1.count("当轮（Round 320）") == 1
assert M1.count("（54,739 字节）") == 1 and M1.count("（43,383 字节）") == 1
assert M1.count("（30,573 字节）") == 0 and M1.count("（28,205 字节）") == 0
assert M1.count("| `map.html` | 103,742 | `a317df6` |") == 1

# ---------- site-nav-audit.md ----------
na = ROOT / "docs/site-nav-audit.md"
A0 = na.read_text()
AL = A0.split("\n")
assert A0.count("| `index.html` | 39,254 |") == 1

def rep2(idx, a, b):
    assert AL[idx].count(a) == 1, (idx, a, AL[idx][:120])
    AL[idx] = AL[idx].replace(a, b, 1)

rep2(10, "| `index.html` | 39,254 |", "| `index.html` | 39,831 |")
rep2(17, "| `map.html` | 102,731 |", "| `map.html` | 103,742 |")
rep2(17, "R319 补第 318 行）", "R319 补第 318 行，R320 补第 319 行）")
rep2(20, "| `now.html` | 21,811 |", "| `now.html` | 21,787 |")
rep2(55, "R319 复算 401,730。", "R319 复算 401,730。R320 复算 403,360。")

BULLET = ("- R320（2027-01-01）：`map.html` 轮次表接上第 319 行、到 103,742（新行 874 字节），两段「表已排到第 N 行」各补一句一直缺的"
          "「第 297 行是 Round 298 补的」（各 34 字节）、串尾又各续一句（各 34 字节），上一段到第 319 行、下一段到第 318 行；"
          "`now.html` 四卡换 315–318、新卡 482 换掉 315 那行 503，台账句换到 `round-319.md` / 二百八十四份 / 一百七十条 / 118,468 字节 / 第 319 行，到 21,787；"
          "`index.html` 的 `Latest` 补 R319 一段、到 39,831、末句改指 `round-319`，三页合计 401,730 → 403,360。"
          "这一轮核到的是长串里的行号断了一处：往尾巴续写的人从不回头看中间，隔几十轮才发现少一句。")
A1 = "\n".join(AL).rstrip("\n") + "\n" + BULLET + "\n"
assert A1.count("- R320（2027-01-01）") == 1
assert A1.endswith("隔几十轮才发现少一句。\n")
assert A1.count("R320 复算 403,360。") == 1
assert A1.count("R320 补第 319 行）") == 1

print("reading-map", len(M0.encode()), "->", len(M1.encode()))
print("site-nav-audit", len(A0.encode()), "->", len(A1.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

rm.write_text(M1)
na.write_text(A1)
print("written")
