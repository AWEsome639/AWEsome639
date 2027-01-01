import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- publish-checks.md ----------
pc = ROOT / "docs/publish-checks.md"
P0 = pc.read_text()
assert P0.endswith("一次也别放过。\n")
assert P0.count("**长串里那串行号要数得连**") == 0
P_ADD = """**长串里那串行号要数得连。** `map.html` 两段「表已排到第 N 行」后面那串逐年累加的补记，讲到「第 296 行是 Round 297 补的」就直接跳到「第 298 行是 Round 299 补的」—— 中间第 297 行（Round 298 补的）缺着一句，几十轮没人发现，因为往串尾续写的人从不回头看中间。这一轮两段各补一句，行号这才从 273 一路连到 319。凡往这种「一段一句」的长串尾巴上续，顺手把行号从头数到尾，缺的当场补。

**大写与小写是两种东西。** 站点这一支头一版将断言写成 `count('Round 319') == 2`，实跑是 1：段首那句是「Round 319 六笔数据全中」，而 href 与锚文字都写作 `round-319`。同一个轮次在这个页面上有两种写法，数的时候各数各的；判「这段写进去了没有」，用中文句子里的那个写法，别用 slug 那个。
"""
P1 = P0.rstrip("\n") + "\n\n" + P_ADD
assert P1.count("**大写与小写是两种东西。**") == 1
assert P1.count("第 297 行（Round 298 补的）") == 1

# ---------- shortlink-inventory.md ----------
si = ROOT / "docs/shortlink-inventory.md"
S0 = si.read_text()
SL = S0.split("\n")
assert SL[2].startswith("时点：Round 319（2027-01-01）。")
assert SL[2].count("401,730 字节") == 1
SL[2] = SL[2].replace("时点：Round 319（2027-01-01）。", "时点：Round 320（2027-01-01）。", 1)
SL[2] = SL[2].replace("401,730 字节", "403,360 字节", 1)

def swap(idx, a, b):
    assert SL[idx].count(a) == 1, (idx, a, SL[idx])
    SL[idx] = SL[idx].replace(a, b, 1)

swap(10, "| `map.html` | 102,731 |", "| `map.html` | 103,742 |")
swap(13, "| `now.html` | 21,811 |", "| `now.html` | 21,787 |")
swap(15, "| `index.html` | 39,254 |", "| `index.html` | 39,831 |")

BULLET = ("- Round 320 换数到 R320：`map.html` 接上第 319 行（新行 874 字节）、两段「表已排到第 N 行」各补一句一直缺的「第 297 行是 Round 298 补的」（各 34 字节）、"
          "两段串尾各续一句（上一段续「第 319 行是 Round 320 补的」、下一段续「第 318 行是 Round 319 补的」，各 34 字节），"
          "到 103,742（长 1,011 字节）；`now.html` 的四张卡从 314–317 换到 315–318，新卡 482 字节、挤掉的 315 那行 503，"
          "台账句里「一百六十九→七十」少三字节、其余四处字数未变，净短 24 字节；"
          "`index.html` 的 `Latest` 补 R319 一段、末句改指 `round-319`、到 39,831（长 577）。"
          "三页合计 401,730 → 403,360（+1,630）。短链仍二百六十七处，这一轮一张未增。")
assert S0.rstrip("\n").split("\n")[-1].startswith("- Round 319 换数到 R319")
assert S0.count("- Round 320 换数到 R320") == 0
S1 = "\n".join(SL).rstrip("\n") + "\n" + BULLET + "\n"
assert S1.count("- Round 320 换数到 R320") == 1
assert S1.endswith("这一轮一张未增。\n")
assert S1.count("| `map.html` | 103,742 |") == 1
assert S1.count("时点：Round 320（2027-01-01）。") == 1

print("publish-checks", len(P0.encode()), "->", len(P1.encode()))
print("shortlink-inventory", len(S0.encode()), "->", len(S1.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

pc.write_text(P1)
si.write_text(S1)
print("written")
