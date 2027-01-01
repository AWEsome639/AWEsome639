import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TAIL = os.path.join(ROOT, 'docs/rounds/index-tail.md')
READ = os.path.join(ROOT, 'docs/rounds/README.md')

ROW = (
    '| 300 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/three-hundred.md`、'
    '`docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、'
    '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
    '`docs/rounds/round-300.md` | 整百这一轮另收一页 `three-hundred.md`（3,332 字节），将三百轮的份数、'
    '页面与四条判据收在一处，不替各轮档案记事；索引两页接上第 299 行（补记页一百五十条、主索引份数句到 '
    'Round 299 / 二百六十四份），「维护口径」再添一条指向那页；站点三页一笔：map 补第 299 行、表后句改到 '
    '299 并注明补行轮次，Now 四卡换 296–299、台账句到 `round-299.md`、一百五十行、九万零三百一十六字节，'
    '首页 `Latest` 补 R299 一段并接了截面页；四份描述型台账分两支收口到 372,888；末者建档 | '
    '截面页新建 3,332 · `458aa91`；index-tail 89,031 → 90,316、主索引 105,421 → 106,118 · `0364760`；'
    'map 82,655 → 83,410、now 21,864 → 21,733、index 29,174 → 29,811 · `b4532da`；'
    '核对单 35,414 → 36,939、短链总账 30,600 → 31,268 · `b8d7c9a`；'
    '阅读地图 70,596 → 71,275、导航审计 24,139 → 24,707 · `31f4b44`；round-300 新建 3,284 · `a0a3be4` |'
)

ROW2 = (
    '| 300 | 2027-01-01 | [round-300.md](round-300.md) | 整百这一轮另收一页 `three-hundred.md`（3,332 字节），'
    '将三百轮的份数、页面、一刻钟里的次序与四条判据收在一处；索引两页接上第 299 行：补记页 89,031 → 90,316、'
    '主索引 105,421 → 106,118、份数句到二百六十四份（`0364760`）；站点三页一笔，map 接上第 299 行、到 83,410，'
    'now 四卡换 296–299、到 21,733，首页补 R299 一段并接了截面页、到 29,811（`b4532da`），十六页合计 372,888；'
    '四份描述型台账分两支收口（`b8d7c9a` / `31f4b44`），建档 3,284（`a0a3be4`）；第六节轮次表补第 299 行。 |'
)

BULLET = (
    '- 一行一轮只记当真落地的事；写稿时列过、最后没发的那一笔，行里不出现，'
    '免得后来对 `git log` 时多出一笔对不上的。'
)


def read(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8')


def out(path, s):
    if os.environ.get('DRY'):
        print('%s %d' % (os.path.basename(path), len(s.encode('utf-8'))))
        return
    with open(path, 'wb') as f:
        f.write(s.encode('utf-8'))


t = read(TAIL)
lines = t.split('\n')
idx = [i for i, l in enumerate(lines) if l.startswith('| 299 | 站点 ')]
assert len(idx) == 1, idx
assert lines[idx[0] + 1] == '', repr(lines[idx[0] + 1][:40])
assert ROW.count('|') == 5, ROW.count('|')
lines.insert(idx[0] + 1, ROW)
bi = [i for i, l in enumerate(lines) if l.startswith('- 三百轮的份数、页面与几条判据收在一页里')]
assert len(bi) == 1, bi
lines.insert(bi[0] + 1, BULLET)
t2 = '\n'.join(lines)
assert t2.count('| 300 | 站点 ') == 1
assert t2.count('| 299 | 站点 ') == 1
out(TAIL, t2)

r = read(READ)
assert r.count('Round 36 到 Round 299，共二百六十四份') == 1
r2 = r.replace('Round 36 到 Round 299，共二百六十四份', 'Round 36 到 Round 300，共二百六十五份')
assert r2.count('| 299 | 2027-01-01 | [round-299.md]') == 1
rl = r2.split('\n')
ri = [i for i, l in enumerate(rl) if l.startswith('| 299 | 2027-01-01 | [round-299.md]')]
assert len(ri) == 1, ri
assert rl[ri[0] + 1] == '', repr(rl[ri[0] + 1][:40])
rl.insert(ri[0] + 1, ROW2)
r3 = '\n'.join(rl)
assert r3.count('| 300 | 2027-01-01 |') == 1
assert r3.count('共二百六十五份') == 1
out(READ, r3)
