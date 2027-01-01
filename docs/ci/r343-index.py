import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW = ('| 342 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
       '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-342.md`、'
       '`docs/rounds/sums-audit.md` | 索引两页接上第 341 行（补记页表行一百九十二 → 一百九十三条、'
       '主索引份数句推到 Round 342 / 三百零六份）；站点三页一笔：map 补第 341 行、到 125,661，'
       '两段表后句一起推到 341 与 340，now 四卡换 341–338、台账句到 `round-341.md` / 三百零六份 / '
       '一百九十二条 / 147,280 字节 / 第 341 行、到 22,139，首页 `Latest` 补 R341 一段、到 54,176；'
       '四份描述型台账按现量口径收口到 439,910；末者建档 3,243，另在对账页表末补 R342 一行。'
       '这一轮有个新鲜的坑：map 两段表后句里「第 339 行是 Round 340 补的」两段各住一枚、链子重叠一段，'
       '一次全页替换会把两段串尾改乱，只好按行号分开改；另在 now 台账句里换字数时少了一个汉字，'
       '靠页面总账对回去。')

tail = TAIL.read_text()
assert tail.endswith('\n')
assert len(tail.encode()) == 147280, len(tail.encode())
TL = tail.split('\n')
j = [k for k, l in enumerate(TL) if l.startswith('| 341 | 站点 ')]
assert len(j) == 1, j
p = j[0]
assert TL[p + 1] == '', repr(TL[p + 1])
assert TL[p + 2].startswith('> 订正'), TL[p + 2][:20]
TL.insert(p + 1, ROW)
tail_out = '\n'.join(TL)
assert tail_out.count('| 342 | 站点 ') == 1
assert tail_out.endswith('\n')
print('index-tail', 147280, '->', len(tail_out.encode()))

readme = IDX.read_text()
assert readme.endswith('\n')
assert len(readme.encode()) == 153952, len(readme.encode())
assert readme.count('Round 36 到 Round 341，共三百零六份') == 1
readme = readme.replace('Round 36 到 Round 341，共三百零六份', 'Round 36 到 Round 342，共三百零七份')
assert readme.count('三百零七份') == 1
PARA = (' Round 342 六笔数据、两仓：索引两页接上第 341 行、到 147,280 与 153,952（`77d052f`），'
        '份数句到三百零六份；站点三页一笔到 125,661 / 22,139 / 54,176（`017b41e`），'
        'map 补第 341 行、两段表后句一起推到 341 与 340，now 四卡换 341–338；'
        '四份描述型台账按现量口径分两支收口到 439,910（`e0d2d69` / `c1309dd`），'
        '建档 3,243（`a20d129`），另在对账页表末补 R342 一行（`7aa713d`）。'
        '另记：map 两段表后句里「第 339 行是 Round 340 补的」两段各住一枚、链子重叠一段，'
        '一次全页替换会把两段串尾改乱，须按行号分开改；now 台账句换字数时少一个汉字，靠页面总账对回去。')
RL = readme.split('\n')
assert len(RL[18].encode()) == 26179
assert RL[18].endswith('落笔前先现量。'), RL[18][-20:]
RL[18] = RL[18] + PARA
assert RL[18].count('Round 342 六笔数据') == 1
TROW = ('| 342 | 2027-01-01 | [round-342.md](round-342.md) | 索引两页接上第 341 行：'
        '补记页 146,186 → 147,280、主索引 152,877 → 153,952、份数句到三百零六份 | '
        '站点三页一笔：map 124,594 → 125,661、now 22,185 → 22,139、index 53,583 → 54,176；'
        '四份台账 79,006 / 56,944 / 99,748 / 53,517；十六页合计 439,910（现量口径） | '
        '`77d052f` `017b41e` `e0d2d69` `c1309dd` `a20d129` `7aa713d` |')
q = [k for k, l in enumerate(RL) if l.startswith('| 341 | 2027-01-01 |')]
assert len(q) == 1, q
r = q[0]
RL.insert(r + 1, TROW)
readme_out = '\n'.join(RL)
assert readme_out.count('| 342 | 2027-01-01 |') == 1
assert readme_out.count('| 342 | 站点 ') == 0
assert readme_out.endswith('\n')
print('README', 153952, '->', len(readme_out.encode()), 'row', len(TROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(tail_out)
IDX.write_text(readme_out)
