import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs' / 'rounds' / 'index-tail.md'
IDX = ROOT / 'docs' / 'rounds' / 'README.md'

ROW = (
    '| 310 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-310.md` | '
    '索引两页接上第 309 行（补记页表行一百五十九 → 一百六十条、主索引份数句推到 Round 309 / 二百七十四份），'
    '「维护口径」这一轮未添；站点三页一笔：map 补第 309 行、到 92,762、表后句改到 309 并注明这一行是 R310 补的，'
    'now 四卡换 306–309、台账句到 `round-309.md` / 一百六十条 / 十万四千零五十二字节 / 第 309 行、到 21,832，'
    '首页 `Latest` 补 R309 一段、到 35,092；四份描述型台账分两支收口到 387,620；末者建档。'
    '这一轮逮住一处顺序坑：干跑的出口写在写盘之后，跑一遍自己就把两页改了；'
    '另记全角空格第二次被键入通道留成半角 | '
    'index-tail 102,720 → 104,052、主索引 115,673 → 116,716 · `a5705b8`；'
    'map 91,843 → 92,762、now 21,823 → 21,832、index 34,604 → 35,092 · `d531880`；'
    '核对单 44,545 → 45,550、短链总账 36,451 → 36,923 · `c123253`；'
    '阅读地图 78,116 → 79,385、导航审计 29,496 → 30,031 · `5ab7ebd`；'
    'round-310 新建 2,983、订正后 3,052 · `b0f3463` |'
)

COUNT_OLD = 'Round 36 到 Round 309，共二百七十四份'
COUNT_NEW = 'Round 36 到 Round 310，共二百七十五份'

SEG = '同一行两处含同一个短句时，链式一次改完再验终值。'
PAR = (
    ' Round 310 用五笔数据将第 309 行接上、四份台账收口到 387,620，一条没红；'
    '三页里 map 长 919 字节、index 长 488、now 只长 9。'
    '这一轮逮住一处顺序坑：干跑的出口写在写盘之后，跑一遍自己就把两页改了，'
    '第二次干跑于是停在「下一行为空行」那条断言上；分支须挪到 `write_text` 之前。'
    '另记：全角空格第二次被键入通道留成半角，回执少三字节，改写成转义写法再断言一次。'
)

TROW = (
    '| 310 | 2027-01-01 | [round-310.md](round-310.md) | '
    '索引两页接上第 309 行：补记页 102,720 → 104,052、主索引 115,673 → 116,716、份数句到二百七十四份（`a5705b8`）；'
    '站点三页一笔，map 接上第 309 行、到 92,762，now 四卡换 306–309、到 21,832，'
    '首页补 R309 一段、到 35,092（`d531880`），十六页合计 387,620；'
    '四份描述型台账分两支收口（`c123253` / `5ab7ebd`），建档 3,052（`b0f3463`）；'
    '第六节轮次表补第 309 行。这一轮逮住一处顺序坑：干跑的出口写在写盘之后，跑一遍自己就把文件改了。 |'
)

s = TAIL.read_text(encoding='utf-8')
assert s.count('| 309 | 站点 ') == 1, 'anchor tail'
i = s.index('| 309 | 站点 ')
j = s.index('\n', i)
assert s[j + 1:j + 2] == '\n', 'next line must be blank'
s2 = s[:j + 1] + ROW + '\n' + s[j + 1:]

r = IDX.read_text(encoding='utf-8')
assert r.count(COUNT_OLD) == 1, 'count sentence'
r2 = r.replace(COUNT_OLD, COUNT_NEW)
assert r2.count(SEG) == 1, 'segment anchor'
r2 = r2.replace(SEG, SEG + PAR)
assert r2.count('| 309 | 2027-01-01 | [round-309.md](round-309.md) |') == 1, 'table anchor idx'
k = r2.index('| 309 | 2027-01-01 | [round-309.md](round-309.md) |')
m = r2.index('\n', k)
r3 = r2[:m + 1] + TROW + '\n' + r2[m + 1:]

print('tail', len(s2.encode('utf-8')), 'idx', len(r3.encode('utf-8')))

if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

TAIL.write_text(s2, encoding='utf-8')
IDX.write_text(r3, encoding='utf-8')
print('written')
