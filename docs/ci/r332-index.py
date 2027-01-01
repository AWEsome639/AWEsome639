import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DRY = os.environ.get("DRY")

SENT = (
    "索引两页接上第 330 行（补记页表行一百八十一 → 一百八十二条、主索引份数句推到 Round 331 / 二百九十六份）；"
    "站点三页一笔：map 补第 330 行、到 114,421，两段表后句一起推到 330 与 329，now 四卡换 330–327、"
    "台账句到 `round-330.md` / 一百八十一条 / 十三万四千三百六十七字节 / 第 330 行、到 22,122，"
    "首页 `Latest` 补 R330 一段、到 47,021；四份描述型台账按现量口径收口到 421,498；"
    "末者建档，另在对账页表末补 R331 一行。这一轮的坑长在常数每轮必换上："
    "map 里以 `<tr><td>` 开头的行全页二百一十七处、插一行后二百一十八处，照上一轮的数字写断言必红；"
    "`publish-checks.md` 的真尾句也换了，上一轮的尾断言同样得重新现量。"
)

BYTES = (
    "index-tail 132,917 → 134,367、主索引 140,835 → 141,870 · `17fa184`；"
    "map 113,378 → 114,421、now 22,058 → 22,122、index 46,375 → 47,021 · `9397ae5`；"
    "核对单 65,830 → 67,022、短链总账 50,604 → 51,101 · `98bd29d`；"
    "阅读地图 91,782 → 92,439、导航审计 44,851 → 45,596 · `9c10b10`；"
    "round-331 新建 4,574 · `ccce016`；sums-audit 3,752 → 3,825 · `51d892d`"
)

p = ROOT / "docs/rounds/index-tail.md"
s = p.read_text()
assert len(s.encode()) == 134367, len(s.encode())
L = s.split("\n")
i = [k for k, l in enumerate(L) if l.startswith("| 330 | 站点 ")]
assert len(i) == 1, i
j = i[0]
parts = L[j].split(" | ")
assert len(parts) == 4, len(parts)
assert parts[1].count("round-330.md") == 1
files = parts[1].replace("round-330.md", "round-331.md")
assert L[j + 1] == ""
ROW = "| 331 | " + files + " | " + SENT + " | " + BYTES + " |"
L.insert(j + 1, ROW)
out = "\n".join(L)
assert out.count("| 331 | 站点 ") == 1
assert out.count("| 330 | 站点 ") == 1
assert "round-331.md" in files and out.count("round-331.md") == 1
print("index-tail", len(s.encode()), "->", len(out.encode()), "row", len(ROW.encode()))

q = ROOT / "docs/rounds/README.md"
r = q.read_text()
assert len(r.encode()) == 141870, len(r.encode())
R = r.split("\n")
k18 = 18
assert R[k18].startswith("Round 36 到 Round 330，共二百九十五份"), R[k18][:40]
assert R[k18].count("Round 36 到 Round 330，共二百九十五份") == 1
R[k18] = R[k18].replace("Round 36 到 Round 330，共二百九十五份", "Round 36 到 Round 331，共二百九十六份")
R[k18] = R[k18] + (
    "Round 331 的六笔数据一律拿上一行改数成篇，两行索引也一样改数不手抄；"
    "`map.html` 里以 `<tr><td>` 开头的行从二百一十七处涨到二百一十八处，此后每轮现量、不再沿用上一轮的常数。"
)
m = [k for k, l2 in enumerate(R) if l2.startswith("| 330 | 2027-01-01 |")]
assert len(m) == 1, m
j2 = m[0]
tparts = R[j2].split(" | ")
assert len(tparts) == 6, len(tparts)
TR = (
    "| 331 | 2027-01-01 | [round-331.md](round-331.md) | "
    "索引两页接上第 330 行：补记页 132,917 → 134,367、主索引 140,835 → 141,870、份数句到二百九十六份 | "
    "站点三页一笔：map 113,378 → 114,421、now 22,058 → 22,122、index 46,375 → 47,021；"
    "四份台账 65,830 / 50,604 / 91,782 / 44,851；十六页合计 421,498（现量口径） | "
    "`17fa184` `9397ae5` `98bd29d` `9c10b10` `ccce016` `51d892d` |"
)
R.insert(j2 + 1, TR)
out2 = "\n".join(R)
assert out2.count("| 331 | 2027-01-01 |") == 1
assert out2.count("round-331.md") == 2, out2.count("round-331.md")
assert out2.count("Round 36 到 Round 331，共二百九十六份") == 1
print("README", len(r.encode()), "->", len(out2.encode()), "row", len(TR.encode()))

if DRY:
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
