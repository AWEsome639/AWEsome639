import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

ROW = "| 328 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-328.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 327 行（补记页表行一百七十八 → 一百七十九条、主索引份数句推到 Round 328 / 二百九十三份）；站点三页一笔：map 补第 327 行、到 111,286，两段表后句一起推到 327 与 326，now 四卡换 327–324、台账句到 `round-327.md` / 一百七十八条 / 十二万九千八百七十八字节 / 第 327 行、到 21,918，首页 `Latest` 补 R327 一段、到 44,910；四份描述型台账按现量口径收口到 416,048；末者建档，另在对账页表末补 R328 一行。这一轮的坑长在样式上：map 里带同样式的段有三处、不止表后那两段，按样式取会多出一处；台账 B 推上去多了一个行首空行、`cmp` 第 1 字节就报；首页末行改指之后旧档案名在整页归零。 | index-tail 128,331 → 129,878、主索引 136,983 → 138,366 · `04cc716`；map 110,240 → 111,286、now 21,856 → 21,918、index 44,137 → 44,910 · `eda4410`；核对单 62,437 → 63,669、短链总账 49,077 → 49,595 · `d17500c`；阅读地图 89,826 → 90,480、导航审计 42,611 → 43,367 · `0c6a4ba`；round-328 新建 4,125 → 4,152 · `e08e72b` `851941`；sums-audit 3,533 → 3,606 · `91fb592` |"

PARA = ' Round 328 六笔数据、两仓：索引两页接上第 327 行、到 129,878 与 138,366（`04cc716`），份数句到二百九十三份；站点三页一笔到 111,286 / 21,918 / 44,910（`eda4410`），map 补第 327 行、两段表后句一起推到 327 与 326，now 四卡换 327–324；四份描述型台账按现量口径分两支收口到 416,048（`d17500c` / `0c6a4ba`），建档 4,152（`e08e72b`，另推一笔订正开头笔数 `851941`），另在对账页表末补 R328 一行（`91fb592`）。另记：`map.html` 里带 `<p style="margin-top:14px">` 的段有三处、不止表后那两段，按样式取会取到三处，得连句内的「表已排到第」一起认；推上去的 `content` 行首多一个空行会让落地文件多一字节，体积对不上要带 blob sha 重推；`index.html` 末行改指新档案后旧名在整页归零，断言写 0。'

TROW = "| 328 | 2027-01-01 | [round-328.md](round-328.md) | 索引两页接上第 327 行：补记页 128,331 → 129,878、主索引 136,983 → 138,366、份数句到二百九十三份 | 站点三页一笔：map 110,240 → 111,286、now 21,856 → 21,918、index 44,137 → 44,910；四份台账 63,669 / 49,595 / 90,480 / 43,367；十六页合计 416,048（现量口径） | `04cc716` `eda4410` `d17500c` `0c6a4ba` `e08e72b` `91fb592` |"

# ---- 补记页
p1 = ROOT / "docs/rounds/index-tail.md"
s1 = p1.read_text()
assert len(s1.encode()) == 129878, len(s1.encode())
L = s1.split("\n")
assert len(L) == 216, len(L)
hits = [i for i, l in enumerate(L) if l.startswith("| 327 | 站点 ")]
assert len(hits) == 1, hits
i = hits[0]
assert L[i + 1] == ""
assert L[i].count("round-327") == 2
assert L[i].startswith("| 327 | 站点 `map.html`")
L.insert(i + 1, ROW)
assert L[i + 2] == ""
out1 = "\n".join(L)
assert out1.count("| 328 | 站点 ") == 1
assert out1.count("| 327 | 站点 ") == 1
assert out1.count("订正（Round 284）") == 1
assert out1.count("## 号与字节的取法") == 1

# ---- 主索引
p2 = ROOT / "docs/rounds/README.md"
s2 = p2.read_text()
assert len(s2.encode()) == 138366, len(s2.encode())
M = s2.split("\n")
assert len(M) == 437, len(M)
assert "Round 36 到 Round 327，共二百九十二份" in M[18]
assert M[18].endswith('改看下一行有没有 `class="round" href`。')
M[18] = M[18].replace("Round 36 到 Round 327，共二百九十二份", "Round 36 到 Round 328，共二百九十三份")
M[18] = M[18] + PARA
h2 = [j for j, l in enumerate(M) if l.startswith("| 327 | 2027-01-01 |")]
assert len(h2) == 1, h2
j = h2[0]
assert M[j + 1] == ""
assert M[j].count("`efbf407`") == 1
M.insert(j + 1, TROW)
assert M[j + 2] == ""
out2 = "\n".join(M)
assert out2.count("| 328 | 2027-01-01 |") == 1
assert out2.count("| 327 | 2027-01-01 |") == 1
assert out2.count("共二百九十三份") == 1
assert out2.count('<p align="center">') == s2.count('<p align="center">')

print("index-tail", len(s1.encode()), "->", len(out1.encode()), "delta", len(out1.encode()) - len(s1.encode()))
print("README", len(s2.encode()), "->", len(out2.encode()), "delta", len(out2.encode()) - len(s2.encode()))
print("row", len(ROW.encode()), "para", len(PARA.encode()), "trow", len(TROW.encode()))

if os.environ.get("DRY"):
    sys.exit(0)

p1.write_text(out1)
p2.write_text(out2)
