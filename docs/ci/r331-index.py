import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

SENT = '索引两页接上第 329 行（补记页表行一百八十 → 一百八十一条、主索引份数句推到 Round 330 / 二百九十五份）；站点三页一笔：map 补第 329 行、到 113,378，两段表后句一起推到 329 与 328，now 四卡换 329–326、台账句到 `round-329.md` / 一百八十条 / 十三万二千九百一十七字节 / 第 329 行、到 22,058，首页 `Latest` 补 R329 一段、到 46,375；四份描述型台账按现量口径收口到 419,745；末者建档，另在对账页表末补 R330 一行。这一轮的坑长在同名未必同数上：map 里 `round-328.md` 只有一处、首页末行的旧档案名倒有两处，照上一轮的常数写会红；`site-nav-audit.md` 里合计也只出现一处。'
BYTES = 'index-tail 131,395 → 132,917、主索引 139,681 → 140,835 · `d0c64d4`；map 112,332 → 113,378、now 21,983 → 22,058、index 45,660 → 46,375 · `e41cd78`；核对单 64,709 → 65,830、短链总账 50,104 → 50,604 · `1298ab0`；阅读地图 91,134 → 91,782、导航审计 44,056 → 44,851 · `c60584e`；round-330 新建 4,558 · `3acdd62`；sums-audit 3,679 → 3,752 · `336597f`'
SEG = ' Round 330 六笔数据、两仓：索引两页接上第 329 行、到 132,917 与 140,835（`d0c64d4`），份数句到二百九十五份；站点三页一笔到 113,378 / 22,058 / 46,375（`e41cd78`），map 补第 329 行、两段表后句一起推到 329 与 328，now 四卡换 329–326；四份描述型台账按现量口径分两支收口到 419,745（`1298ab0` / `c60584e`），建档 4,558（`3acdd62`），另在对账页表末补 R330 一行（`336597f`）。另记：同名未必同数，map 里 `round-328.md` 只一处、首页末行旧名两处，照上一轮的常数写断言会红。'

# ---------------- index-tail.md ----------------
p = ROOT / "docs/rounds/index-tail.md"
s = p.read_text()
assert len(s.encode()) == 132917, len(s.encode())
L = s.split("\n")
hits = [k for k, l in enumerate(L) if l.startswith("| 329 | 站点 ")]
assert len(hits) == 1, hits
i = hits[0]
assert L[i + 1] == "", repr(L[i + 1])[:20]
parts = L[i].split(" | ")
assert len(parts) == 4, len(parts)
files = parts[1].replace("round-329.md", "round-330.md")
assert files.count("round-330.md") == 1
ROW = "| 330 | " + files + " | " + SENT + " | " + BYTES + " |"
assert ROW.startswith("| 330 | 站点 `map.html`")
assert ROW.endswith(" |")
L.insert(i + 1, ROW)
out = "\n".join(L)
assert out.count("| 330 | 站点 ") == 1
assert out.count("| 329 | 站点 ") == 1
assert out.endswith("\n")

# ---------------- rounds/README.md ----------------
q = ROOT / "docs/rounds/README.md"
r = q.read_text()
assert len(r.encode()) == 140835, len(r.encode())
R = r.split("\n")
assert R[18].count("Round 36 到 Round 329，共二百九十四份") == 1
R[18] = R[18].replace("Round 36 到 Round 329，共二百九十四份", "Round 36 到 Round 330，共二百九十五份")
assert R[18].endswith("上一轮那个一，是旧档案名归零的数。"), R[18][-24:]
R[18] = R[18] + SEG
hits2 = [k for k, l in enumerate(R) if l.startswith("| 329 | 2027-01-01")]
assert len(hits2) == 1, hits2
j = hits2[0]
T = R[j]
assert T.count("round-329.md") == 2
assert T.count("129,878 → 131,395") == 1
NROW = (T.replace("| 329 |", "| 330 |")
        .replace("[round-329.md](round-329.md)", "[round-330.md](round-330.md)")
        .replace("第 328 行：补记页 129,878 → 131,395、主索引 138,366 → 139,681、份数句到二百九十四份",
                 "第 329 行：补记页 131,395 → 132,917、主索引 139,681 → 140,835、份数句到二百九十五份")
        .replace("map 110,240 → 111,286、now 21,856 → 21,918、index 44,137 → 44,910",
                 "map 112,332 → 113,378、now 21,983 → 22,058、index 45,660 → 46,375")
        .replace("四份台账 63,669 / 49,595 / 90,480 / 43,367", "四份台账 64,709 / 50,104 / 91,134 / 44,056")
        .replace("十六页合计 416,048", "十六页合计 417,909")
        .replace("`04cc716` `eda4410` `d17500c` `0c6a4ba` `e08e72b` `91fb592`",
                 "`d0c64d4` `e41cd78` `1298ab0` `c60584e` `3acdd62` `336597f`"))
assert NROW.count("round-330.md") == 2, NROW
assert NROW.count("132,917") == 1 and NROW.count("140,835") == 1
assert "d0c64d4" in NROW and "336597f" in NROW
R.insert(j + 1, NROW)
out2 = "\n".join(R)
assert out2.count("| 330 | 2027-01-01") == 1
assert out2.endswith("\n")

print("index-tail", len(s.encode()), "->", len(out.encode()), "delta", len(out.encode()) - len(s.encode()), "row", len(ROW.encode()))
print("README", len(r.encode()), "->", len(out2.encode()), "delta", len(out2.encode()) - len(r.encode()), "seg", len(SEG.encode()), "row", len(NROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
