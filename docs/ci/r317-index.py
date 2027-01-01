import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

p1 = ROOT / 'docs/rounds/index-tail.md'
p2 = ROOT / 'docs/rounds/README.md'

t = p1.read_text(encoding='utf-8')
r = p2.read_text(encoding='utf-8')

ROW = ('| 316 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；'
       '主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、'
       '`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-316.md` | '
       '索引两页接上第 315 行（补记页表行一百六十六 → 一百六十七条、'
       '主索引份数句推到 Round 315 / 二百八十份），「维护口径」这一轮未添；'
       '站点三页一笔：map 补第 315 行、到 98,121、表后句改到 315 并注明这一行是 R316 补的，'
       'now 四卡换 312–315、台账句到 `round-315.md` / 一百六十六条 / 十一万二千六百零五字节 / 第 315 行、'
       '到 21,908（这回是往短里走），首页 `Latest` 补 R315 一段、到 37,717；'
       '四份描述型台账分两支收口到 395,680；末者建档。'
       '这一轮六处栽在同一件事：凡断言整页或整档出现几次，都先猜数——'
       '站点两支猜 1 与 3、真值都是 2，台账 A 又连错四处，往后一律写「旧值 + k」。'
       ' | index-tail 111,127 → 112,605、主索引 122,150 → 123,238 · `914424f`；'
       'map 97,246 → 98,121、now 21,935 → 21,908、index 37,319 → 37,717 · `f95956a`；'
       '核对单 49,878 → 50,503、短链总账 39,564 → 40,258 · `9ad292f`；'
       '阅读地图 81,537 → 82,053、导航审计 32,924 → 33,672 · `964bec4`；'
       'round-316 新建 2,965 · `230bc43` |')

L = t.split('\n')
idx = [i for i, l in enumerate(L) if l.startswith('| 315 | 站点 ')]
assert len(idx) == 1, idx
i = idx[0]
assert L[i + 1] == '', repr(L[i + 1])
assert ROW not in t
old_t = t.count('| 316 |')
L2 = L[:i + 1] + [ROW] + L[i + 1:]
new_t = '\n'.join(L2)
assert new_t.count('| 316 |') == old_t + 1, (old_t, new_t.count('| 316 |'))
assert len(new_t.encode()) == len(t.encode()) + len(ROW.encode()) + 1

OLD_N = 'Round 36 到 Round 315，共二百八十份'
NEW_N = 'Round 36 到 Round 316，共二百八十一份'
assert r.count(OLD_N) == 1

R = r.split('\n')
assert R[18].endswith('十六页合计 394,434。'), R[18][-40:]
PARA = (' Round 316 五笔数据一次全中，可断言里的常数又成了这一轮的病：'
        '站点两支猜 1 与 3、真值都是 2（now 的卡片与台账句同名一份档案名，'
        '首页段里又只写短号 `R315`），台账 A 连错四处、台账 B 错一处，一处也没猜对；'
        '往后一律写成「旧值 + k」，解不出的先现量。'
        '`now.html` 是往短里走的 —— 新卡 503 减掉挤掉的 524，'
        '台账句那几处替换各短三字节，净短 27。'
        '索引两页到 112,605 / 123,238，站点三页到 98,121 / 21,908 / 37,717，十六页合计 395,680。')
assert PARA not in r
R[18] = R[18] + PARA

ti = [i for i, l in enumerate(R) if l.startswith('| 315 | 2027-01-01 | [round-315.md]')]
assert len(ti) == 1, ti
j = ti[0]
assert R[j + 1] == '', repr(R[j + 1])
TROW = ('| 316 | 2027-01-01 | [round-316.md](round-316.md) | '
        '索引两页接上第 315 行：补记页 111,127 → 112,605、'
        '主索引 122,150 → 123,238、份数句到二百八十份（`914424f`）；')
assert TROW not in r
R2 = R[:j + 1] + [TROW] + R[j + 1:]
new_r = '\n'.join(R2).replace(OLD_N, NEW_N)
assert new_r.count(OLD_N) == 0
assert new_r.count(NEW_N) == r.count(NEW_N) + 1
assert new_r.count('\n' + TROW) == r.count('\n' + TROW) + 1
assert new_r.count('| 316 | 2027-01-01 |') == r.count('| 316 | 2027-01-01 |') + 1

if os.environ.get('DRY'):
    print('index-tail', len(t.encode()), '->', len(new_t.encode()))
    print('rounds/README', len(r.encode()), '->', len(new_r.encode()))
    sys.exit(0)

p1.write_text(new_t, encoding='utf-8')
p2.write_text(new_r, encoding='utf-8')
print('index-tail', len(new_t.encode()))
print('rounds/README', len(new_r.encode()))
