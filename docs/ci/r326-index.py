import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

IT = ROOT / 'docs/rounds/index-tail.md'
RM = ROOT / 'docs/rounds/README.md'

NEW = '| 325 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-325.md` | 索引两页接上第 324 行（补记页表行一百七十五 → 一百七十六条、主索引份数句推到 Round 325 / 二百九十份）；站点三页一笔：map 补第 324 行、到 108,276，两段表后句一起推到 324 与 323，now 四卡换 324–321、台账句到 `round-324.md` / 一百七十五条 / 十二万五千四百五十七字节 / 第 324 行、到 21,786，首页 `Latest` 补 R324 一段、到 43,074；四份描述型台账分两支收口到 410,136；末者建档。这一轮的坑长在抄：上一轮按字数记的 845 被抄成字节写进断言，真值 1344；站点载荷「扫描」抄成「扇描」，两字同为三字节，`wc -c` 看不出来，只有 `cmp` 抓到第 1206 字节。 | index-tail 124,122 → 125,457、主索引 133,333 → 134,607 · `2922e92`；map 107,376 → 108,276、now 21,796 → 21,786、index 42,325 → 43,074 · `b88bf66`；核对单 58,987 → 60,058、短链总账 46,682 → 47,455 · `3994961`；阅读地图 87,597 → 88,286、导航审计 40,201 → 41,015 · `d3a5cae`；round-325 新建 3,206 · `9e1387e` |'

PARA = ' Round 325 五笔数据、两仓：索引两页接上第 324 行，站点三页一笔把 map 推到 108,276、now 换成 321–324 四张、首页补 R324 一段，四份台账分两支收口，末者建档；十六页合计 410,136，首破四十一万。这一轮头一个坑是把上一轮按字数记的 845 当字节写进断言，真值 1344；二是站点载荷「扫描」抄成「扇描」，两字同为三字节，`wc -c` 一模一样，只有 `cmp` 抓到第 1206 字节；三是 now 四张卡改成插、删、验序三步分开，下标位移便删不错行。'

ROW = '| 325 | 2027-01-01 | [round-325.md](round-325.md) | 索引两页接上第 324 行：补记页 124,122 → 125,457、主索引 133,333 → 134,607、份数句到二百九十份 | 站点三页一笔：map 107,376 → 108,276、now 21,796 → 21,786、index 42,325 → 43,074；四份台账 60,058 / 47,455 / 88,286 / 41,015；十六页合计 410,136 | `2922e92` `b88bf66` `3994961` `d3a5cae` `9e1387e` |'

s = IT.read_text()
L = s.split('\n')
assert L[183].startswith('| 324 | 站点 '), L[183][:40]
assert L[184] == ''
assert sum(1 for x in L if x.startswith('| 324 | 站点 ')) == 1
assert len(NEW.encode()) > 1000
L.insert(184, NEW)
s2 = '\n'.join(L)
assert s2.count('| 325 | 站点 ') == 1
assert len(s2.encode()) - len(s.encode()) == len(NEW.encode()) + 1, (len(s2.encode()), len(s))

r = RM.read_text()
assert r.count('Round 36 到 Round 324，共二百八十九份') == 1
assert r.count('| 325 |') == 0
R = r.split('\n')
assert R[18].endswith('首破四十万之后连着十五轮往上涨。'), R[18][-30:]
R[18] = R[18].replace('Round 36 到 Round 324，共二百八十九份', 'Round 36 到 Round 325，共二百九十份') + PARA
assert R[310].startswith('| 324 | 2027-01-01 |'), R[310][:30]
assert R[311] == ''
assert R[312].startswith('<p align="center">')
R.insert(311, ROW)
r2 = '\n'.join(R)
assert r2.count('| 325 | 2027-01-01 |') == 1
assert '共二百九十份' in r2 and '共二百八十九份' not in r2

if os.environ.get('DRY'):
    print('dry ok', len(NEW.encode()), len(PARA.encode()), len(ROW.encode()))
    sys.exit(0)

IT.write_text(s2)
RM.write_text(r2)
print('written', len(s2.encode()), len(r2.encode()))
