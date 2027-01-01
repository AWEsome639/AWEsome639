import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _ in range(3):
    ROOT = ROOT.parent

TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW = (
    '| 313 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-313.md` | '
    '索引两页接上第 312 行（补记页表行一百六十三 → 一百六十四条、主索引份数句推到 Round 312 / 二百七十七份），'
    '「维护口径」这一轮未添；站点三页一笔：map 补第 312 行、到 95,461、表后句改到 312 并注明这一行是 R313 补的，'
    'now 四卡换 309–312、台账句到 `round-312.md` / 一百六十三条 / 十万八千二百一十三字节 / 第 312 行、到 21,895，'
    '首页 `Latest` 补 R312 一段、到 36,499；四份描述型台账分两支收口到 391,789；末者建档。'
    '这一轮栽在同一处两回：站点载荷头一版将插卡写成了赋值（`W[first] = CARD`），把 311 那张换成了 312，'
    '断言又写成 `== 3`，跑出几张就断言几张；改 `insert` 并按内容删掉 308 那张才拦住。另记跑红之后先复位工作树 | '
    'index-tail 106,836 → 108,213、主索引 118,797 → 119,740 · `a32ed5f`；'
    'map 94,548 → 95,461、now 21,889 → 21,895、index 36,161 → 36,499 · `ac28c94`；'
    '核对单 47,286 → 48,248、短链总账 37,903 → 38,468 · `cf5a81a`；'
    '阅读地图 80,077 → 80,505、导航审计 31,142 → 31,760 · `c56bf2c`；'
    'round-313 新建 3,190 · `4f05984` |'
)

PARA = (
    ' Round 313 五笔数据一次全中，站点那支却跑红两回：头一版将插卡写成了赋值，'
    '`W[first] = CARD` 把 311 那张换成了 312，四卡成了 312 / 310 / 309，'
    '断言还写成 `== 3`，跑出几张就断言几张，等于自己替自己圆谎；'
    '第二版改 `new.insert(cards[0], CARD)` 并按内容删掉 308 那张，断言回到 `== 4` 才拦住。'
    '跑红之后先 `git checkout -- .` 复位、`git fetch` 取回新载荷，再干跑实跑，'
    '`git diff --stat` 只报三页各一两行。`now.html` 只长 6 字节 —— 新卡 512 减掉挤掉的 506，'
    '台账句那五处替换全等长。'
)

ROW312 = (
    '| 313 | 2027-01-01 | [round-313.md](round-313.md) | '
    '索引两页接上第 312 行：补记页 106,836 → 108,213、主索引 118,797 → 119,740、份数句到二百七十七份（`a32ed5f`）；'
    '站点三页一笔，map 接上第 312 行、到 95,461，now 四卡换 309–312、到 21,895，'
    '首页补 R312 一段、到 36,499（`ac28c94`），十六页合计 391,789；'
    '四份描述型台账分两支收口（`cf5a81a` / `c56bf2c`），建档 3,190（`4f05984`）；'
    '索引两页表行到一百六十四条。这一轮逮住插卡坑：赋值换卡、断言自证，改 insert 与 `== 4` 才认。|'
)

old_t = TAIL.read_text(encoding='utf-8')
lines = old_t.split('\n')
hits = [k for k, l in enumerate(lines) if l.startswith('| 312 | 站点 ')]
assert len(hits) == 1, hits
j = hits[0]
assert lines[j + 1] == '', repr(lines[j + 1])
assert old_t.count('| 313 |') == 0
new_lines = lines[:j + 1] + [ROW] + lines[j + 1:]
new_t = '\n'.join(new_lines)
assert new_t.count(ROW) == 1
assert new_t.count('| 313 |') == 2, new_t.count('| 313 |')
assert new_t.endswith('\n')

old_i = IDX.read_text(encoding='utf-8')
assert old_i.count('Round 36 到 Round 312，共二百七十七份') == 1
i1 = old_i.replace('Round 36 到 Round 312，共二百七十七份', 'Round 36 到 Round 313，共二百七十八份')
assert i1.count('共二百七十八份') == 1
TAILANCHOR = '那三十九字节正是新卡 524 减掉被挤掉的 485。'
assert i1.count(TAILANCHOR) == 1
i2 = i1.replace(TAILANCHOR, TAILANCHOR + PARA)
assert i2.count('Round 313 五笔数据一次全中') == 1
ilines = i2.split('\n')
rhits = [k for k, l in enumerate(ilines) if l.startswith('| 312 | 2027-01-01 | [round-312.md](round-312.md) |')]
assert len(rhits) == 1, rhits
r = rhits[0]
assert ilines[r + 1] == '', repr(ilines[r + 1])
assert i2.count('round-313.md](round-313.md)') == 0
new_i = '\n'.join(ilines[:r + 1] + [ROW312] + ilines[r + 1:])
assert new_i.count('round-313.md](round-313.md)') == 1
assert new_i.count('| 313 | 2027-01-01 |') == 1
assert new_i.endswith('\n')

print('tail', len(old_t.encode()), '->', len(new_t.encode()))
print('index', len(old_i.encode()), '->', len(new_i.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(new_t, encoding='utf-8')
IDX.write_text(new_i, encoding='utf-8')
print('written')
