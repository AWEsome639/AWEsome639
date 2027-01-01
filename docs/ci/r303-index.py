# -*- coding: utf-8 -*-
"""Round 303: 索引两页接上第 302 行。"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

TAIL = os.path.join(ROOT, 'docs', 'rounds', 'index-tail.md')
IDX = os.path.join(ROOT, 'docs', 'rounds', 'README.md')

ROW_TAIL = (
    '| 302 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-302.md` | '
    '索引两页接上第 301 行（补记页表行一百五十一 → 一百五十二条、主索引份数句推到 Round 301 / 二百六十六份），'
    '「维护口径」再添一条「交给 Actions 的 yml，先在本机解一遍再推」；站点三页一笔：map 补第 301 行、到 85,284、'
    '表后句改到 301 并注明这一行是 R302 补的，Now 四卡换 298–301、台账句到 `round-301.md` / 一百五十二条 / '
    '九万三千二百四十字节、到 21,782，首页 `Latest` 补 R301 一段、到 30,633；四份描述型台账分两支收口到 375,633；'
    '末者建档。另有两处错落在核对单：`<ul class="now">` 行首四个空格让 `l ==` 零命中，干跑打印的长度是改后值 | '
    'index-tail 91,795 → 93,240、主索引 106,790 → 107,815 · `189689e`；'
    'map 84,356 → 85,284、now 21,740 → 21,782、index 30,132 → 30,633 · `2956518`；'
    '核对单 38,070 → 38,573、短链总账 31,811 → 32,331 · `4000cdb`；'
    '阅读地图 72,079 → 72,749、导航审计 25,190 → 25,647 · `32e7f59`；'
    'round-302 新建 2,997 · `d459a4d` |'
)

ROW_IDX = (
    '| 302 | 2027-01-01 | [round-302.md](round-302.md) | '
    '索引两页接上第 301 行：补记页 91,795 → 93,240、主索引 106,790 → 107,815、份数句到二百六十六份（`189689e`），'
    '「维护口径」另添一条「交给 Actions 的 yml，先在本机解一遍再推」；站点三页一笔，map 接上第 301 行、到 85,284，'
    'now 四卡换 298–301、到 21,782，首页补 R301 一段、到 30,633（`2956518`），十六页合计 375,633；'
    '四份描述型台账分两支收口（`4000cdb` / `32e7f59`），建档 2,997（`d459a4d`）；第六节轮次表补第 301 行。'
    '另有两处错写进了核对单：行首空白也是内容、干跑打印的长度不可当改前值。 |'
)

OLD_CNT = 'Round 36 到 Round 301，共二百六十六份'
NEW_CNT = 'Round 36 到 Round 302，共二百六十七份'

OLD_END = '重推一份内容没改过的 yml 不会变好，得先改内容再推。'
NEW_END = OLD_END + (
    ' Round 302 用五笔数据将第 301 行接上、四份台账收口到 375,633，一条没红；'
    '三页里 map 长 928 字节、index 长 501、now 只长 42（新卡比挤掉的那张略长）。'
    '两条错都落在核对单里：`<ul class="now">` 那行前头还有四个空格，按行首对齐去断言会零命中，得先 `strip`；'
    '干跑里打印的 `len` 若在改写之后取，左数其实是改后长度，会看着像回退。'
)

with open(TAIL, 'r', encoding='utf-8') as f:
    s = open(TAIL, encoding='utf-8').read()
lines = s.split('\n')
pos = [i for i, l in enumerate(lines) if l.startswith('| 301 | 站点 ')]
assert len(pos) == 1, 'index-tail 第 301 行定位失败: %r' % (pos,)
assert lines[pos[0] + 1] == '', 'index-tail 第 301 行后不是空行'
lines.insert(pos[0] + 1, ROW_TAIL)
s2 = '\n'.join(lines)
assert s2.count(ROW_TAIL) == 1
assert s2.count('| 302 | 站点 ') == 1

with open(IDX, encoding='utf-8') as f:
    t = f.read()
assert t.count(OLD_CNT) == 1, '份数句命中数 %d' % t.count(OLD_CNT)
t2 = t.replace(OLD_CNT, NEW_CNT)
assert t2.count(OLD_END) == 1, '段尾句命中数 %d' % t2.count(OLD_END)
t2 = t2.replace(OLD_END, NEW_END)
l2 = t2.split('\n')
pos2 = [i for i, l in enumerate(l2) if l.startswith('| 301 | 2027-01-01 | [round-301.md]')]
assert len(pos2) == 1, '主索引第 301 行定位失败: %r' % (pos2,)
l2.insert(pos2[0] + 1, ROW_IDX)
t2 = '\n'.join(l2)
assert t2.count(ROW_IDX) == 1
assert t2.count('| 302 | 2027-01-01 |') == 1

if os.environ.get('DRY'):
    print('tail', len(s.encode()), '->', len(s2.encode()))
    print('idx ', len(t.encode()), '->', len(t2.encode()))
    sys.exit(0)

with open(TAIL, 'w', encoding='utf-8') as f:
    f.write(s2)
with open(IDX, 'w', encoding='utf-8') as f:
    f.write(t2)
print('ok', len(s2.encode()), len(t2.encode()))
