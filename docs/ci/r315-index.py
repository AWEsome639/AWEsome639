import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW314 = ("| 314 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、"
    "`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、"
    "`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-314.md` | "
    "索引两页接上第 313 行（补记页表行一百六十四 → 一百六十五条、主索引份数句推到 Round 313 / 二百七十八份），"
    "「维护口径」这一轮未添；站点三页一笔：map 补第 313 行、到 96,368、表后句改到 313 并注明这一行是 R314 补的，"
    "now 四卡换 310–313、台账句到 `round-313.md` / 一百六十四条 / 十万九千六百六十七字节 / 第 313 行、到 21,904，"
    "首页 `Latest` 补 R313 一段、到 36,903；四份描述型台账分两支收口到 393,109；末者建档。"
    "这一轮两处小坑都出在载荷源头：根目录按层数数多算了一层（`for _ in range(3)` 叠在 `__file__` 的 `.parent` 之上），"
    "`read_text` 直接报 `FileNotFoundError`；同份载荷还留着 `count('| 313 |') == 2`，新行只含一处，判据自己就歪了。"
    " | index-tail 108,213 → 109,667、主索引 119,740 → 120,954 · `c5332dc`；"
    "map 95,461 → 96,368、now 21,895 → 21,904、index 36,499 → 36,903 · `d85a36e`；"
    "核对单 48,248 → 48,991、短链总账 38,468 → 38,952 · `bfece84`；"
    "阅读地图 80,505 → 81,021、导航审计 31,760 → 32,213 · `e65a123`；"
    "round-314 新建 3,120 · `bd89f41` |")

TAIL_OLD = TAIL.read_text(encoding='utf-8')
TAIL_L = TAIL_OLD.split('\n')
hits = [i for i, l in enumerate(TAIL_L) if l.startswith('| 313 | 站点')]
assert len(hits) == 1, hits
i = hits[0]
assert TAIL_L[i + 1] == '', repr(TAIL_L[i + 1])
assert ROW314.count('| 314 |') == 1
TAIL_NEW = TAIL_L[:i + 1] + [ROW314] + TAIL_L[i + 1:]
new_t = '\n'.join(TAIL_NEW)

MAIN_OLD = MAIN.read_text(encoding='utf-8')
MAIN_L = MAIN_OLD.split('\n')
s18 = MAIN_L[18]
assert s18.count('Round 36 到 Round 313，共二百七十八份') == 1
assert s18.count('台账句那五处替换全等长。') == 1
s18 = s18.replace('Round 36 到 Round 313，共二百七十八份', 'Round 36 到 Round 314，共二百七十九份')
R314P = (" Round 314 五笔数据一次全中，只在载荷源头栽了两处：头一版将 `ROOT` 写成 "
    "`for _ in range(3): ROOT = ROOT.parent`，可 `__file__` 的 `.parent` 已算过一次，根就指到克隆的上一层，"
    "`read_text` 直接报 `FileNotFoundError`；改成 `Path(__file__).resolve().parent.parent.parent` 才落地。"
    "同份载荷还留着 `assert new_t.count('| 313 |') == 2`，而新插的那行只有一处 `| 313 |`，判据自己就歪了——"
    "断言里的常数也得先解量一遍。站点那支反倒一次过：干跑 907 / 9 / 404，实跑差 907 / 9 / 404。")
s18 = s18 + R314P
MAIN_L[18] = s18

rowhits = [i for i, l in enumerate(MAIN_L) if l.startswith('| 313 | 2027-01-01 | [round-313.md]')]
assert len(rowhits) == 1, rowhits
j = rowhits[0]
ROW314M = ("| 314 | 2027-01-01 | [round-314.md](round-314.md) | 索引两页接上第 313 行：补记页 108,213 → 109,667、"
    "主索引 119,740 → 120,954、份数句到二百七十八份（`c5332dc`）；站点三页一笔，map 接上第 313 行、到 96,368，"
    "now 四卡换 310–313、到 21,904，首页补 R313 一段、到 36,903（`d85a36e`），十六页合计 393,109；"
    "四份描述型台账分两支收口（`bfece84` / `e65a123`），建档 3,120（`bd89f41`）；索引两页表行到一百六十五条。"
    "这一轮栽在载荷源头：根目录按层数数多算一层，断言里的常数也写歪一处。|")
assert ROW314M.count('[round-314.md]') == 1
MAIN_L = MAIN_L[:j + 1] + [ROW314M] + MAIN_L[j + 1:]
new_m = '\n'.join(MAIN_L)

assert new_t.count('| 314 |') == TAIL_OLD.count('| 314 |') + 1
assert new_m.count('| 314 | 2027-01-01') == MAIN_OLD.count('| 314 | 2027-01-01') + 1
assert new_m.count('Round 36 到 Round 314，共二百七十九份') == 1
assert new_m.count('Round 314 五笔数据一次全中') == 1

if os.environ.get('DRY'):
    print('dry', len(new_t.encode()), len(new_m.encode()))
    sys.exit(0)

TAIL.write_text(new_t, encoding='utf-8')
MAIN.write_text(new_m, encoding='utf-8')
print('done', len(new_t.encode()), len(new_m.encode()))
