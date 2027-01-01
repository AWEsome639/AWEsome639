import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

ROW = (
    '| 322 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；'
    '主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、'
    '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-322.md` '
    '| 索引两页接上第 321 行（补记页表行一百七十二 → 一百七十三条、主索引份数句推到 Round 322 / 二百八十七份）；'
    '站点三页一笔：map 补第 321 行、到 105,579，两段表后句一起推到 321 与 320，'
    'now 四卡换 318–321、台账句到 `round-321.md` / 一百七十二条 / 十二万一千四百零二字节 / 第 321 行、到 21,785，'
    '首页 `Latest` 补 R321 一段、到 40,963；四份描述型台账分两支收口到 406,327；末者建档。'
    '这一轮的坑只有一个字：索引载荷里有一个字写成了繁体，同一路径连推三次才定稿，'
    '多出两笔 `ci:` commit，数据提交只认落定那一笔；短链总账里上一轮多写的「并行」二字也顺手订正。 '
    '| index-tail 120,107 → 121,402、主索引 129,354 → 130,517 · `a24e813`；'
    'map 104,685 → 105,579、now 21,795 → 21,785、index 40,434 → 40,963 · `a6b5bad`；'
    '核对单 55,805 → 56,848、短链总账 44,223 → 45,068 · `79bd55a`；'
    '阅读地图 85,475 → 86,148、导航审计 37,727 → 38,517 · `66fd829`；'
    'round-322 新建 2,878 · `27bbc94` |'
)

tail = TAIL.read_text(encoding='utf-8')
tl = tail.split('\n')
hits = [k for k, l in enumerate(tl) if l.startswith('| 321 | 站点 ')]
assert len(hits) == 1, hits
k = hits[0]
assert tl[k + 1] == '', repr(tl[k + 1])
assert tail.count('| 322 | 站点 ') == 0
tl.insert(k + 1, ROW)
new_tail = '\n'.join(tl)
assert new_tail.count('| 322 | 站点 ') == 1
assert len(tl) == len(tail.split('\n')) + 1
TAIL.write_text(new_tail, encoding='utf-8')

main = MAIN.read_text(encoding='utf-8')
ml = main.split('\n')
OLD_N = 'Round 36 到 Round 321，共二百八十六份'
NEW_N = 'Round 36 到 Round 322，共二百八十七份'
assert main.count(OLD_N) == 1
idx = [k for k, l in enumerate(ml) if l.startswith(OLD_N)]
assert len(idx) == 1, idx
i = idx[0]
ml[i] = ml[i].replace(OLD_N, NEW_N, 1)

PARA = (
    ' Round 322 六笔数据（其中两笔是同一路径的 `ci:` 重推，不算数据），两仓次序照旧：'
    '索引两页先接第 321 行，站点三页随后接第 321 行，四份描述型台账分两支收口，末者建档。'
    '这一轮只在一个字上栽了跟头——索引载荷里有一个字写成了繁体，图案体积一模一样，`len` 一点看不出来，'
    '同一路径连推三次才定稿，多出两笔 `ci:` commit，数据提交只认落定那一笔，往回对账时别把它当成一轮做了两笔数据。'
    '另外上一轮短链总账里多写了一个词，这一轮改掉了。'
    '索引两页到 121,402 / 130,517，站点三页到 105,579 / 21,785 / 40,963，十六页合计 406,327。'
)
assert ml[i].rstrip().endswith('十六页合计 404,914。')
ml[i] = ml[i].rstrip() + PARA

trow = (
    '| 322 | 2027-01-01 | [round-322.md](round-322.md) | 索引两页接上第 321 行：'
    '补记页 120,107 → 121,402、主索引 129,354 → 130,517、份数句到二百八十七份（`a24e813`）；'
    '站点三页一笔，map 接上第 321 行、到 105,579，now 四卡换 318–321、到 21,785，'
    '首页补 R321 一段、到 40,963（`a6b5bad`），十六页合计 406,327；'
    '四份描述型台账分两支收口（`79bd55a` / `66fd829`），建档 2,878（`27bbc94`）；'
    '索引两页表行到一百七十三条。这一轮索引载荷同一路径连推三次才定稿（一个字写成繁体、一处数字引错），'
    '多出的两笔 `ci:` 不算数据；短链总账里上一轮多写的「并行」二字顺手订正。 |'
)
hits2 = [k for k, l in enumerate(ml) if l.startswith('| 321 | 2027-01-01 |')]
assert len(hits2) == 1, hits2
assert ml[hits2[0] + 1] == '', repr(ml[hits2[0] + 1])
ml.insert(hits2[0] + 1, trow)

new_main = '\n'.join(ml)
assert new_main.count('| 322 | 2027-01-01 |') == 1
assert new_main.count(NEW_N) == 1
MAIN.write_text(new_main, encoding='utf-8')

print('tail', len(new_tail), 'main', len(new_main))
