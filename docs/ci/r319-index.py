#!/usr/bin/env python3
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

IT = ROOT / 'docs/rounds/index-tail.md'
RD = ROOT / 'docs/rounds/README.md'

# ---------- index-tail.md ----------
it = IT.read_text(encoding='utf-8')
L = it.split('\n')
idx = [i for i, l in enumerate(L) if l.startswith('| 317 | 站点 ')]
assert len(idx) == 1, idx
j = idx[0]
assert L[j + 1] == '', repr(L[j + 1])
assert it.count('| 318 | 站点 ') == 0

ROW = (
    '| 318 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-318.md` | '
    '索引两页接上第 317 行（补记页表行一百六十八 → 一百六十九条、主索引份数句推到 Round 317 / 二百八十二份），'
    '「维护口径」这一轮未添；站点三页一笔：map 补第 317 行、到 101,779、表后句改到 317 并注明这一行是 R318 补的，'
    'now 四卡换 314–317、台账句到 `round-317.md` / 一百六十八条 / 十一万五千四百三十九字节 / 第 317 行、到 21,860'
    '（连着三轮往短里走），首页 `Latest` 补 R317 一段、到 38,705；四份描述型台账分两支收口到 400,278；'
    '末者建档，同时补齐主索引里被截在第 `914424f` 处的第 316 行。这一轮最要紧的不是加是补——长表当锚替换只写进前半句，'
    '残行停在「份数句到二百八十份（`914424f`）；」便收不住口，补完之后将「续行之前先把上一行读全」写进了核对单。 '
    '| index-tail 114,001 → 115,439、主索引 124,009 → 125,895 · `eb5ef52`；map 98,998 → 101,779、'
    'now 21,866 → 21,860、index 38,100 → 38,705 · `12652b0`；核对单 51,387 → 52,352、短链总账 41,002 → 41,744 · `b78b21c`；'
    '阅读地图 82,569 → 83,205、导航审计 34,499 → 35,434 · `c7283c1`；round-318 新建 3,094 · `9aecfa9` |'
)
assert '\n' not in ROW
L.insert(j + 1, ROW)
new_it = '\n'.join(L)
assert new_it.count('| 318 | 站点 ') == 1
assert new_it.startswith('\n')

# ---------- rounds/README.md ----------
rd = RD.read_text(encoding='utf-8')
OLD = 'Round 36 到 Round 317，共二百八十二份'
NEW = 'Round 36 到 Round 318，共二百八十三份'
assert rd.count(OLD) == 1, rd.count(OLD)
rd = rd.replace(OLD, NEW)

TAIL = '站点三页到 98,998 / 21,866 / 38,100，十六页合计 396,898。'
assert rd.count(TAIL) == 1, rd.count(TAIL)
ADD = (' Round 318 收在 400,278，首破四十万：索引两页到 115,439 / 125,895，站点三页到 101,779 / 21,860 / 38,705；'
       '这一轮做的主要是补 —— 上一轮将长表当锚替换时只写进前半句，主索引第 316 行停在「份数句到二百八十份'
       '（`914424f`）；」便断了，补完顺带将「续行之前先把上一行读全」记进核对单。')
rd = rd.replace(TAIL, TAIL + ADD)

r318 = ('| 318 | 2027-01-01 | [round-318.md](round-318.md) | 索引两页接上第 317 行：补记页 114,001 → 115,439、'
        '主索引 124,009 → 125,895、份数句到二百八十二份（`eb5ef52`）；站点三页一笔，map 接上第 317 行、到 101,779，'
        'now 四卡换 314–317、到 21,860，首页补 R317 一段、到 38,705（`12652b0`），十六页合计 400,278；'
        '四份描述型台账分两支收口（`b78b21c` / `c7283c1`），建档 3,094（`9aecfa9`）；索引两页表行到一百六十九条。'
        '这一轮把上一轮截在第 `914424f` 处的第 316 行补齐了：残行只写到前半句、没有 `|` 收尾，公开页上挂了整一轮。|')
R = rd.split('\n')
k = [i for i, l in enumerate(R) if l.startswith('| 317 | 2027-01-01 |')]
assert len(k) == 1, k
assert not R[k[0] + 1].startswith('| 318 |')
R.insert(k[0] + 1, r318)
new_rd = '\n'.join(R)
assert new_rd.count('| 318 | 2027-01-01 |') == 1

print('index-tail', len(it.encode()), '->', len(new_it.encode()))
print('README', len(rd.encode()), '->', len(new_rd.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

IT.write_text(new_it, encoding='utf-8')
RD.write_text(new_rd, encoding='utf-8')
print('written')
