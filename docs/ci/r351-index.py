import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
IT = ROOT / 'docs/rounds/index-tail.md'
RM = ROOT / 'docs/rounds/README.md'

TAIL_ROW = (
    '| 350 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-350.md`、`docs/rounds/sums-audit.md` '
    '| 索引两页接上第 349 行（补记页表行二百 → 二百零一条、主索引份数句到「Round 36 到 Round 349，共三百一十四份」）；'
    '站点三页一笔：map 补第 349 行、到 134,485，两段表后句一起推到 349 与 348，'
    'now 四卡换 349–346、台账句到 `round-349.md` / 三百一十四份 / 二百条 / 157,659 字节 / 第 349 行、到 22,069，'
    '首页 `Latest` 补 R349 一段、到 59,655；四份描述型台账按现量口径收口到 454,143；'
    '末者建档 4,110，另在对账页表末补 R350 一行，并追一笔算式订正的补丁（`map.html` 两段表后句的续长「合 70」实为 68，只改字、字节不变）。'
    '这一轮的坑有四处：份数句改到「三百一十四份」后全页仍住五枚，按四枚写必红；'
    '`map.html` 两段表后句的尾句「第 348 行是 Round 349 补的」改后住两枚，按一枚写必红；'
    '`now.html` 的「三百一十四份」只住台账句一处，按两枚写也红；补记页那行比上一轮长六十一字节，行宽须现量。 |'
)

IDX_ROW = (
    '| 350 | 2027-01-01 | [round-350.md](round-350.md) | 索引两页接上第 349 行：'
    '补记页 156,279 → 157,659、主索引 162,419 → 163,704、份数句到三百一十五份 '
    '| 站点三页一笔：map 133,373 → 134,485、now 22,072 → 22,069、index 58,972 → 59,655；'
    '四份台账 92,771 / 61,944 / 104,926 / 59,229；十六页合计 454,143（现量口径） '
    '| `bbf5612` `f7bc525` `36e6dae` `be97969` `6c0de80` `1137e8a` `53667ab` |'
)

IDX_TAIL = (
    ' Round 350 六笔数据、两仓：索引两页接上第 349 行、到 157,659 与 163,704（`bbf5612`），份数句到三百一十四份；'
    '站点三页一笔到 134,485 / 22,069 / 59,655（`f7bc525`），map 补第 349 行、两段表后句一起推到 349 与 348，now 四卡换 349–346；'
    '四份描述型台账按现量口径分两支收口到 454,143（`36e6dae` / `be97969`），建档 4,110（`6c0de80`），'
    '另在对账页表末补 R350 一行（`1137e8a`），并追一笔算式订正（`53667ab`）。'
    '另记：份数句改到「三百一十四份」后全页仍住五枚（新段两枚、新表行一枚，另两枚在 R348 段与 R348 表行）；'
    '`map.html` 两段表后句本轮重叠、「第 348 行是 Round 349 补的」改后住两枚；`now.html` 的「三百一十四份」只住台账句一处；'
    '台账里「合 70」实为 68，纯数字替换字节不变、`ls-tree` 看不出，只能读字核对并单追补丁。'
)

s = IT.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 157659, len(s.encode())
L = s.split('\n')
j = [k for k, l in enumerate(L) if l.startswith('| 349 | 站点 ')]
assert len(j) == 1, j
i = j[0]
assert L[i + 1] == ''
assert L[i + 2].startswith('> 订正')
assert L[i].count('|') == 4
rows_before = sum(1 for l in L if l.startswith('| ') and '|' in l)
L.insert(i + 1, TAIL_ROW)
it_out = '\n'.join(L)
assert it_out.count('| 350 | 站点 ') == 1
assert it_out.endswith('\n')

t = RM.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 163704, len(t.encode())
R = t.split('\n')
old = 'Round 36 到 Round 349，共三百一十四份'
assert t.count(old) == 1
assert R[18].count(old) == 1
R[18] = R[18].replace(old, 'Round 36 到 Round 350，共三百一十五份') + IDX_TAIL
k = [n for n, l in enumerate(R) if l.startswith('| 349 | 2027-01-01 | ')]
assert len(k) == 1, k
n = k[0]
assert R[n + 1] == ''
assert R[n].count('|') == 7
R.insert(n + 1, IDX_ROW)
rm_out = '\n'.join(R)

print('index-tail', 157659, '->', len(it_out.encode()), 'row', len(TAIL_ROW.encode()), 'rows', rows_before)
print('README', 163704, '->', len(rm_out.encode()), 'row', len(IDX_ROW.encode()), 'tail', len(IDX_TAIL.encode()))
for w in ['三百一十五份', '三百一十四份', '三百一十三份', 'round-350.md', '| 350 |']:
    print('  ', w, it_out.count(w), rm_out.count(w))

if os.environ.get('DRY'):
    sys.exit(0)

IT.write_text(it_out)
RM.write_text(rm_out)
