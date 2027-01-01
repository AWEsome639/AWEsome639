import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
IT = ROOT / "docs/rounds/index-tail.md"
RM = ROOT / "docs/rounds/README.md"

ROW = "| 324 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-324.md` | 索引两页接上第 323 行（补记页表行一百七十四 → 一百七十五条、主索引份数句推到 Round 324 / 二百八十九份）；站点三页一笔：map 补第 323 行、到 107,376，两段表后句一起推到 323 与 322，now 四卡换 323–320、台账句到 `round-323.md` / 一百七十四条 / 十二万四千一百二十二字节 / 第 323 行、到 21,796，首页 `Latest` 补 R323 一段、到 42,325；四份描述型台账分两支收口到 409,497；末者建档。这一轮的坑长在手抄那一笔：长载荷从本机抄进调用参数时少了「上下文」三字，落地比干跑少九字节；另有一处断言拿字数当字节，122,777 被量成 77,025。 | index-tail 122,777 → 124,122、主索引 131,949 → 133,333 · `4d824f7`；map 106,476 → 107,376、now 21,801 → 21,796、index 41,636 → 42,325 · `d8d94f0`；核对单 57,823 → 58,987、短链总账 45,886 → 46,682 · `c168964`；阅读地图 86,872 → 87,597、导航审计 39,346 → 40,201 · `2a2a548`；round-324 新建 3,106 · `d6eb80f` |"

ROWS = "| 324 | 2027-01-01 | [round-324.md](round-324.md) | 索引两页接上第 323 行：补记页 122,777 → 124,122、主索引 131,949 → 133,333、份数句到二百八十九份（`4d824f7`）；站点三页一笔，map 接上第 323 行、到 107,376，now 四卡换 323–320、到 21,796，首页补 R323 一段、到 42,325（`d8d94f0`），十六页合计 409,497；四份描述型台账分两支收口（`c168964` / `2a2a548`），建档 3,106（`d6eb80f`）；索引两页表行到一百七十五条。这一轮长载荷抄进调用参数时少了三个字，落地比干跑少九字节，长稿的落地字节与干跑字节要对同一张单子。 |"

PARA = " Round 324 五笔数据、两仓次序照旧：索引两页先接第 323 行、站点三页随后接第 323 行、四份描述型台账分两支、末者建档。这一轮的坑不在库里，在手抄那一步：站点载荷本机写好是 6,241 字节，抄进调用参数只剩 6,232，「上下文」三字丢了，落地比干跑少九字节，内容没坏，只是那一句短了一截；另有一处断言拿字数当字节，122,777 被量成 77,025。索引两页到 124,122 / 133,333，站点三页到 107,376 / 21,796 / 42,325，十六页合计 409,497，首破四十万之后连着十五轮往上涨。"

s = IT.read_text(encoding="utf-8")
assert len(s.encode()) == 124122, len(s.encode())
L = s.split("\n")
idx = [i for i, x in enumerate(L) if x.startswith("| 323 | 站点 ")]
assert len(idx) == 1, idx
i = idx[0]
assert len(L[i].encode()) == 1344, len(L[i].encode())
assert L[i + 1] == "", repr(L[i + 1])
L.insert(i + 1, ROW)
assert L[i + 1].startswith("| 324 | 站点 ")
assert L[i + 2] == "", repr(L[i + 2])
assert len(L[i + 1].encode()) > 800, len(L[i + 1].encode())
out1 = "\n".join(L)

s2 = RM.read_text(encoding="utf-8")
assert len(s2.encode()) == 133333, len(s2.encode())
L2 = s2.split("\n")
assert L2[18].startswith("Round 36 到 Round 323，共二百八十八份")
assert L2[18].endswith("首破四十万之后连着十四轮往上涨。")
L2[18] = L2[18].replace("Round 323，共二百八十八份", "Round 324，共二百八十九份", 1) + PARA
assert L2[18].count("二百八十九份") == 1
k = [i for i, x in enumerate(L2) if x.startswith("| 323 | 2027-01-01 | [round-323.md]")]
assert len(k) == 1, k
kk = k[0]
assert L2[kk + 1] == "", repr(L2[kk + 1])
L2.insert(kk + 1, ROWS)
assert L2[kk + 1].startswith("| 324 | 2027-01-01 |")
assert L2[kk + 2] == "", repr(L2[kk + 2])
out2 = "\n".join(L2)

print("index-tail new bytes:", len(out1.encode()), "delta", len(out1.encode()) - 124122)
print("readme new bytes:", len(out2.encode()), "delta", len(out2.encode()) - 133333)

if os.environ.get("DRY"):
    sys.exit(0)

IT.write_text(out1, encoding="utf-8")
RM.write_text(out2, encoding="utf-8")
print("written")
