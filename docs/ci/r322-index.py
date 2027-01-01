import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent

ROW = "| 321 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-321.md` | 索引两页接上第 320 行（补记页表行一百七十一 → 一百七十二条、主索引份数句推到 Round 321 / 二百八十六份）；站点三页一笔：map 补第 320 行、到 104,685，now 四卡换 317–320、台账句到 `round-321.md` / 一百七十一条 / 十二万零一百零七字节 / 第 320 行、到 21,795，首页 `Latest` 补 R320 一段、到 40,434；四份描述型台账分两支收口到 404,914；末者建档。这一轮没挖出新的旧账，只将 map 表后两段「表已排到第 N 行」连着第二轮一起推（320 与 319）—— 差一轮的缺口原样挂着，只是不再扩大，要收口得整段重写。 | index-tail 118,468 → 120,107、主索引 128,145 → 129,354 · `a0f66ca`；map 103,742 → 104,685、now 21,787 → 21,795、index 39,831 → 40,434 · `86d0593`；核对单 54,739 → 55,805、短链总账 43,383 → 44,223 · `b173e7c`；阅读地图 84,754 → 85,475、导航审计 36,949 → 37,727 · `e539a0a`；round-321 新建 2,852 · `b6736ff` |"

SEG = " Round 321 六笔数据，两仓次序照旧：索引两页先接第 320 行，站点三页随后接第 320 行，四份描述型台账分两支收口，末者建档。这一轮没挖出新的旧账，只能将 map 表后两段「表已排到第 N 行」说明连着第二轮一起往前推（上面那段到 320、下面那段到 319）—— 两段本就差着一轮，同步推进只是不再扩大，缺口还在，要收口只能整段重写。索引两页到 120,107 / 129,354，站点三页到 104,685 / 21,795 / 40,434，十六页合计 404,914。"

ROW2 = "| 321 | 2027-01-01 | [round-321.md](round-321.md) | 索引两页接上第 320 行：补记页 118,468 → 120,107、主索引 128,145 → 129,354、份数句到二百八十六份（`a0f66ca`）；站点三页一笔，map 接上第 320 行、到 104,685，now 四卡换 317–320、到 21,795，首页补 R320 一段、到 40,434（`86d0593`），十六页合计 404,914；四份描述型台账分两支收口（`b173e7c` / `e539a0a`），建档 2,852（`b6736ff`）；索引两页表行到一百七十二条。这一轮两段「表已排到第 N 行」连着第二轮一起推，差一轮的缺口还在。|"

p = ROOT / "docs/rounds/index-tail.md"
s = p.read_text(encoding="utf-8")
L = s.split("\n")
idx = [i for i, l in enumerate(L) if l.startswith("| 320 | 站点 ")]
assert len(idx) == 1, idx
i = idx[0]
assert L[i + 1] == "", repr(L[i + 1])
L.insert(i + 1, ROW)
tail = "\n".join(L)
assert tail.count("| 321 | 站点 ") == 1

q = ROOT / "docs/rounds/README.md"
r = q.read_text(encoding="utf-8")
assert r.count("Round 36 到 Round 320，共二百八十五份") == 1
r = r.replace("Round 36 到 Round 320，共二百八十五份", "Round 36 到 Round 321，共二百八十六份")
anchor = "教训照旧：凡断言整页出现几次，写「旧值 + k」。"
assert r.count(anchor) == 1, r.count(anchor)
r = r.replace(anchor, anchor + SEG)
lines = r.split("\n")
j = [k for k, l in enumerate(lines) if l.startswith("| 320 | 2027-01-01 | [round-320.md](round-320.md) |")]
assert len(j) == 1, j
assert lines[j[0] + 1] == "", repr(lines[j[0] + 1])
lines.insert(j[0] + 1, ROW2)
r = "\n".join(lines)
assert r.count("| 321 | 2027-01-01 |") == 1

if os.environ.get("DRY"):
    print(len(tail.encode()), len(r.encode()))
    sys.exit(0)
p.write_text(tail, encoding="utf-8")
q.write_text(r, encoding="utf-8")
print(len(tail.encode()), len(r.encode()))
