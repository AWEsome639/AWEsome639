import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent

r = ROOT / "docs/reading-map.md"
a = r.read_text(encoding="utf-8")
L = a.split("\n")
assert L[4].startswith("表里的字节数是 2027-01-01 当轮（Round 321）的")
L[4] = L[4].replace("当轮（Round 321）的", "当轮（Round 322）的")
rows = [
    ("| 首页 | `index.html` | 40,434 | `86d0593` |", "| 首页 | `index.html` | 40,963 | `a6b5bad` |"),
    ("| Map | `map.html` | 104,685 | `86d0593` |", "| Map | `map.html` | 105,579 | `a6b5bad` |"),
    ("| Now | `now.html` | 21,795 | `86d0593` |", "| Now | `now.html` | 21,785 | `a6b5bad` |"),
]
for old, new in rows:
    hit = [n for n, l in enumerate(L) if l.startswith(old)]
    assert len(hit) == 1, (old, hit)
    L[hit[0]] = L[hit[0]].replace(old, new)
led = [
    ("| 主索引 | 同仓 `docs/rounds/README.md` | 129,354 字节 | 一轮一行，表体止于第 320 行 |",
     "| 主索引 | 同仓 `docs/rounds/README.md` | 130,517 字节 | 一轮一行，表体止于第 321 行 |"),
    ("| 补记 | 同仓 `docs/rounds/index-tail.md` | 120,107 字节，表行一百七十一条（含表头两行，数据 153–320，另有一行是第 225 行的归属订正） |",
     "| 补记 | 同仓 `docs/rounds/index-tail.md` | 121,402 字节，表行一百七十二条（含表头两行，数据 153–321，另有一行是第 225 行的归属订正） |"),
    ("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 320 行 |",
     "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 321 行 |"),
]
for old, new in led:
    hit = [n for n, l in enumerate(L) if l.startswith(old)]
    assert len(hit) == 1, (old[:30], hit)
    L[hit[0]] = L[hit[0]].replace(old, new)
assert L[54].count("（55,805 字节）") == 1
assert L[54].count("（44,223 字节）") == 1
L[54] = L[54].replace("（55,805 字节）", "（56,848 字节）").replace("（44,223 字节）", "（45,068 字节）")
a = "\n".join(L)

TAIL = "\n\n".join([
    "Round 322 这一轮收口到 406,327：核对单 55,805 → 56,848、短链总账 44,223 → 45,068（`79bd55a`）、本页与导航审计随之换数。这一轮将 `map.html` 那两段「表已排到第 N 行」推到 321 与 320，仍是两段、仍差一轮；收口要整段重写成一段，不是每轮各续一句。",
    "索引两页也在这一轮接上第 321 行：补记页 120,107 → 121,402、主索引 129,354 → 130,517（`a24e813`）；站点三页 104,685 → 105,579 / 21,795 → 21,785 / 40,434 → 40,963（`a6b5bad`），十六页合计到 406,327。两条新行写的都是 R321 那一轮的账：六笔数据、两仓、四份台账加一份建档。",
])
assert a.endswith("\n")
a = a.rstrip("\n") + TAIL + "\n"

r2 = ROOT / "docs/site-nav-audit.md"
b = r2.read_text(encoding="utf-8")
M = b.split("\n")
for old, new in [("| `index.html` | 40,434 | 16 |", "| `index.html` | 40,963 | 16 |"),
                 ("| `now.html` | 21,795 | 11 |", "| `now.html` | 21,785 | 11 |")]:
    hit = [n for n, l in enumerate(M) if l.startswith(old)]
    assert len(hit) == 1, (old, hit)
    M[hit[0]] = M[hit[0]].replace(old, new)
mp = [n for n, l in enumerate(M) if l.startswith("| `map.html` | 104,685 | 12 |")]
assert len(mp) == 1, mp
assert M[mp[0]].count("R321 补第 320 行") == 1
M[mp[0]] = M[mp[0]].replace("| `map.html` | 104,685 | 12 |", "| `map.html` | 105,579 | 12 |")
M[mp[0]] = M[mp[0]].replace("R321 补第 320 行", "R321 补第 320 行，R322 补第 321 行")
s4 = [n for n, l in enumerate(M) if l.startswith("- 这一页的字节也记真数")]
assert len(s4) == 1, s4
assert M[s4[0]].endswith("R321 复算 404,914。"), repr(M[s4[0]][-30:])
M[s4[0]] = M[s4[0]] + "R322 复算 406,327。"
b = "\n".join(M)

NEW = "- R322（2027-01-01）：`map.html` 轮次表接上第 321 行、到 105,579（新行 825 字节），两段「表已排到第 N 行」一起推 —— 上一段到第 321 行并续「第 321 行是 Round 322 补的」、下一段到第 320 行并续「第 320 行是 Round 321 补的」，各 34 字节；`now.html` 四卡从 316–319 换到 317–320、新卡 484 换掉 317 那行 497，台账句换到 `round-321.md` / 二百八十六份 / 一百七十二条 / 121,402 字节 / 第 321 行，到 21,785；`index.html` 的 `Latest` 补 R321 一段、到 40,963、末句改指 `round-321`，三页合计 404,914 → 406,327。这一轮核到的是同号不同义：补记页第 321 行是轮次账，站点第六节第 321 行是表行账。"
assert b.endswith("\n")
b = b.rstrip("\n") + "\n\n" + NEW + "\n"

if os.environ.get("DRY"):
    print(len(a.encode()), len(b.encode()))
    sys.exit(0)
r.write_text(a, encoding="utf-8")
r2.write_text(b, encoding="utf-8")
print(len(a.encode()), len(b.encode()))
