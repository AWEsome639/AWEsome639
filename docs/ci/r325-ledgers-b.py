import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs/reading-map.md"
NA = ROOT / "docs/site-nav-audit.md"

P1 = "Round 325 这一轮收口到 410,136：核对单 58,987 → 60,058、短链总账 46,682 → 47,455（`3994961`）、本页与导航审计随之换数。这一轮将 `map.html` 那两段「表已排到第 N 行」推到 324 与 323，仍是两段、仍差一轮；收口那句话已经挂了好几轮，这一轮依旧只各改一个数。"
P2 = "索引两页也在这一轮接上第 324 行：补记页 124,122 → 125,457、主索引 133,333 → 134,607（`2922e92`）；站点三页 107,376 → 108,276 / 21,796 → 21,786 / 42,325 → 43,074（`b88bf66`），十六页合计到 410,136。两条新行写的都是 R324 那一轮的账：五笔数据、两仓、四份台账加一份建档。"

BUL = "- R325（2027-01-01）：`map.html` 轮次表接上第 324 行、到 108,276（新行 831 字节），两段「表已排到第 N 行」一起推 —— 上一段到第 324 行并续「第 324 行是 Round 325 补的」、下一段到第 323 行并续「第 323 行是 Round 324 补的」，各 34 字节；`now.html` 四卡从 320–323 换到 321–324、新卡 474 换掉 320 那行 484，台账句换到 `round-324.md` / 二百八十九份 / 一百七十五条 / 125,457 字节 / 第 324 行，到 21,786；`index.html` 的 `Latest` 补 R324 一段、到 43,074、末句改指 `round-324`，三页合计 409,497 → 410,136。这一轮核到的是跨轮抄数：索引载荷将上一轮按字数记下的 845 当字节写进断言，头一遍就红、真值 1344。"


def rep(line, old, new, n=1):
    assert line.count(old) == n, (old, line.count(old))
    return line.replace(old, new, n)


s = RM.read_text(encoding="utf-8")
assert len(s.encode()) == 87597, len(s.encode())
L = s.split("\n")
assert L[4].count("Round 324") == 1
L[4] = L[4].replace("Round 324", "Round 325", 1)
L[12] = rep(L[12], "| 42,325 | `d8d94f0` |", "| 43,074 | `b88bf66` |")
L[19] = rep(L[19], "| 107,376 | `d8d94f0` |", "| 108,276 | `b88bf66` |")
L[20] = rep(L[20], "| 21,796 | `d8d94f0` |", "| 21,786 | `b88bf66` |")
L[50] = rep(L[50], "133,333 字节", "134,607 字节")
L[50] = rep(L[50], "第 323 行", "第 324 行")
L[51] = rep(L[51], "124,122 字节", "125,457 字节")
L[51] = rep(L[51], "一百七十四条", "一百七十五条")
L[51] = rep(L[51], "153–323", "153–324")
L[52] = rep(L[52], "第 323 行", "第 324 行")
L[54] = rep(L[54], "58,987 字节", "60,058 字节")
L[54] = rep(L[54], "46,682 字节", "47,455 字节")
assert L[12].startswith("| 首页 | `index.html` | 43,074 |"), L[12]
assert L[19].startswith("| Map | `map.html` | 108,276 |"), L[19]
assert L[20].startswith("| Now | `now.html` | 21,786 |"), L[20]
assert L[327].startswith("索引两页也在这一轮接上第 323 行"), L[327][:30]
L.insert(len(L) - 1, P1)
L.insert(len(L) - 1, "")
L.insert(len(L) - 1, P2)
out_r = "\n".join(L)
assert out_r.rstrip("\n").endswith("四份台账加一份建档。"), repr(out_r[-30:])

t = NA.read_text(encoding="utf-8")
assert len(t.encode()) == 40201, len(t.encode())
T = t.split("\n")
assert T[10].startswith("| `index.html` | 42,325 | 16 |"), T[10]
T[10] = rep(T[10], "| 42,325 |", "| 43,074 |")
assert T[17].startswith("| `map.html` | 107,376 | 12 |"), T[17]
T[17] = rep(T[17], "| 107,376 |", "| 108,276 |")
T[17] = rep(T[17], "，R324 补第 323 行） |", "，R324 补第 323 行，R325 补第 324 行） |")
assert T[20].startswith("| `now.html` | 21,796 | 11 |"), T[20]
T[20] = rep(T[20], "| 21,796 |", "| 21,786 |")
T[55] = rep(T[55], "R324 复算 409,497。", "R324 复算 409,497。R325 复算 410,136。")
assert T[152].startswith("- R324（2027-01-01）"), T[152][:20]
body = "\n".join(T)
out_n = body.rstrip("\n") + "\n\n" + BUL + "\n"

print("rm", len(out_r.encode()), len(out_r.encode()) - 87597)
print("na", len(out_n.encode()), len(out_n.encode()) - 40201)

if os.environ.get("DRY"):
    sys.exit(0)

RM.write_text(out_r, encoding="utf-8")
NA.write_text(out_n, encoding="utf-8")
print("written")
