import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = '| 329 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-329.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 328 行（补记页表行一百七十九 → 一百八十条、主索引份数句推到 Round 329 / 二百九十四份）；站点三页一笔：map 补第 328 行、到 112,332，两段表后句一起推到 328 与 327，now 四卡换 328–325、台账句到 `round-328.md` / 一百七十九条 / 十三万一千三百九十五字节 / 第 328 行、到 21,983，首页 `Latest` 补 R328 一段、到 45,660；四份描述型台账按现量口径收口到 417,909；末者建档，另在对账页表末补 R329 一行。这一轮的坑长在断言上：map 里以 `<tr><td>` 开头的行全页二百一十六处、不止第六节那张表那么些行，按「表行数」写断言必红；首页末行改指后新档案名在整页出现两处，上一轮那个一，是旧档案名归零的数。 | index-tail 129,878 → 131,395、主索引 138,366 → 139,681 · `166d6bd`；map 111,286 → 112,332、now 21,918 → 21,983、index 44,910 → 45,660 · `a9d1db1`；核对单 63,669 → 64,709、短链总账 49,595 → 50,104 · `576bfad`；阅读地图 90,480 → 91,134、导航审计 43,367 → 44,056 · `f639c11`；round-329 新建 4,076 · `f47838b`；sums-audit 3,606 → 3,679 · `52c5088` |'

SEG = ' Round 329 六笔数据、两仓：索引两页接上第 328 行、到 131,395 与 139,681（`166d6bd`），份数句到二百九十四份；站点三页一笔到 112,332 / 21,983 / 45,660（`a9d1db1`），map 补第 328 行、两段表后句一起推到 328 与 327，now 四卡换 328–325；四份描述型台账按现量口径分两支收口到 417,909（`576bfad` / `f639c11`），建档 4,076（`f47838b`），另在对账页表末补 R329 一行（`52c5088`）。另记：断言里的常数一律先现量再写，map 里以 `<tr><td>` 开头的行全页二百一十六处、不止那张表的行数；首页末行改指之后新档案名在整页出现两处，上一轮那个一，是旧档案名归零的数。'

# --- index-tail.md
p = ROOT / "docs/rounds/index-tail.md"
s = p.read_text()
assert len(s.encode()) == 131395, len(s.encode())
L = s.split("\n")
hits = [k for k, l in enumerate(L) if l.startswith("| 328 | 站点 ")]
assert len(hits) == 1, hits
i = hits[0]
assert L[i + 1] == ""
assert L[i].count("1516") == 0
L.insert(i + 1, ROW)
out = "\n".join(L)
assert out.count("| 329 | 站点 ") == 1
assert out.count("| 328 | 站点 ") == 1
assert out.endswith("\n")

# --- rounds/README.md
q = ROOT / "docs/rounds/README.md"
r = q.read_text()
assert len(r.encode()) == 139681, len(r.encode())
R = r.split("\n")
assert R[18].count("Round 36 到 Round 328，共二百九十三份") == 1
R[18] = R[18].replace("Round 36 到 Round 328，共二百九十三份", "Round 36 到 Round 329，共二百九十四份")
assert R[18].endswith("断言写 0。"), R[18][-20:]
R[18] = R[18] + SEG
hits2 = [k for k, l in enumerate(R) if l.startswith("| 328 | 2027-01-01")]
assert len(hits2) == 1, hits2
j = hits2[0]
T = R[j]
assert T.count("round-328.md") == 2
assert T.count("128,331 → 129,878") == 1
NROW = (T.replace("| 328 |", "| 329 |")
        .replace("round-328.md", "round-329.md")
        .replace("128,331 → 129,878", "129,878 → 131,395")
        .replace("136,983 → 138,366", "138,366 → 139,681")
        .replace("第 327 行", "第 328 行")
        .replace("二百九十三份", "二百九十四份"))
assert NROW.count("round-329.md") == 2, NROW
assert NROW.count("129,878") == 1 and NROW.count("131,395") == 1
R.insert(j + 1, NROW)
out2 = "\n".join(R)
assert out2.count("| 329 | 2027-01-01") == 1
assert out2.endswith("\n")

print("index-tail", len(s.encode()), "->", len(out.encode()), "delta", len(out.encode()) - len(s.encode()))
print("row", len(ROW.encode()))
print("README", len(r.encode()), "->", len(out2.encode()), "delta", len(out2.encode()) - len(r.encode()))
print("seg", len(SEG.encode()), "row", len(NROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p.write_text(out)
q.write_text(out2)
