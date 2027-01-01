import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW = '| 315 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-315.md` | 索引两页接上第 314 行（补记页表行一百六十五 → 一百六十六条、主索引份数句推到 Round 314 / 二百七十九份），「维护口径」这一轮未添；站点三页一笔：map 补第 314 行、到 97,246、表后句改到 314 并注明这一行是 R315 补的，now 四卡换 311–314、台账句到 `round-314.md` / 一百六十五条 / 十一万一千一百二十七字节 / 第 314 行、到 21,935，首页 `Latest` 补 R314 一段、到 37,319；四份描述型台账分两支收口到 394,434；末者建档。这一轮两处小坑都在载荷源头：索引那支写着 `assert new_t.count(' + chr(124) + ' 314 ' + chr(124) + ') == 2`，而补记页原本一处 `| 314 |` 都没有、插完也只一处，判据又手打了；站点那支回执 5,202、本机 5,273，`diff` 才看出末尾核四张卡顺序的 `assert` 没抄进正文。 | index-tail 109,667 → 111,127、主索引 120,954 → 122,150 · `61c6ca6`；map 96,368 → 97,246、now 21,904 → 21,935、index 36,903 → 37,319 · `b47bc3e`；核对单 48,991 → 49,878、短链总账 38,952 → 39,564 · `ec9e07b`；阅读地图 81,021 → 81,537、导航审计 32,213 → 32,924 · `cf3f6ef`；round-315 新建 2,904 · `2693230` |'

PARA = ' Round 315 五笔数据一次全中，可载荷源头又栽了两处：索引那支将断言写成 `count(' + chr(39) + '| 314 |' + chr(39) + ') == 2`，而补记页原本一处 `| 314 |` 都没有、插完也只一处，改成「旧值 + 1」才过；站点那支推上去回执 5,202、本机 5,273，`diff` 一看只是末尾核四张卡顺序的 `assert` 没抄进正文，功能不受影响。索引两页到 111,127 / 122,150，站点三页到 97,246 / 21,935 / 37,319，十六页合计 394,434。'

MAIN_ROW = '| 315 | 2027-01-01 | [round-315.md](round-315.md) | 索引两页接上第 314 行：补记页 109,667 → 111,127、主索引 120,954 → 122,150、份数句到二百七十九份（`61c6ca6`）；站点三页一笔，map 接上第 314 行、到 97,246，now 四卡换 311–314、到 21,935，首页补 R314 一段、到 37,319（`b47bc3e`），十六页合计 394,434；四份描述型台账分两支收口（`ec9e07b` / `cf3f6ef`），建档 2,904（`2693230`）；索引两页表行到一百六十六条。这一轮栽在载荷源头：断言常数又手打一处，站点载荷还漏抄了末尾一行断言。|'

OLD_COUNT = 'Round 36 到 Round 314，共二百七十九份'
NEW_COUNT = 'Round 36 到 Round 315，共二百八十份'

# --- index-tail.md ---
t = TAIL.read_text(encoding='utf-8')
assert t.count(OLD_COUNT) == 0, 'tail should not carry the count sentence'
L = t.split('\n')
hits = [i for i, l in enumerate(L) if l.startswith('| 314 | 站点 ')]
assert len(hits) == 1, hits
tail_old = t.count('| 315 |')
L.insert(hits[0] + 1, ROW)
new_t = '\n'.join(L)
assert new_t.count('| 315 |') == tail_old + 1, (tail_old, new_t.count('| 315 |'))
assert new_t.endswith('\n'), 'tail must keep trailing newline'

# --- README.md ---
m = MAIN.read_text(encoding='utf-8')
assert m.count(OLD_COUNT) == 1, m.count(OLD_COUNT)
M = m.split('\n')
assert M[18].count(OLD_COUNT) == 1, 'count sentence on line 19'
M[18] = M[18].replace(OLD_COUNT, NEW_COUNT)
anchor = '站点那支反倒一次过：干跑 907 / 9 / 404，实跑差 907 / 9 / 404。'
assert M[18].count(anchor) == 1, M[18].count(anchor)
M[18] = M[18].replace(anchor, anchor + PARA)
prev = m.count('| 315 | 2027-01-01 |')
rows = [i for i, l in enumerate(M) if l.startswith('| 314 | 2027-01-01 | [round-314.md]')]
assert len(rows) == 1, rows
M.insert(rows[0] + 1, MAIN_ROW)
new_m = '\n'.join(M)
assert new_m.count('| 315 | 2027-01-01 |') == prev + 1, (prev, new_m.count('| 315 | 2027-01-01 |'))
assert new_m.count(NEW_COUNT) == 1
assert new_m.count(OLD_COUNT) == 0
assert new_m.endswith('\n'), 'README must keep trailing newline'

print('tail', len(t.encode()), '->', len(new_t.encode()))
print('main', len(m.encode()), '->', len(new_m.encode()))
print('tail lines', len(t.split('\n')), '->', len(L), 'main lines', len(M))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(new_t, encoding='utf-8')
MAIN.write_text(new_m, encoding='utf-8')
print('written')
