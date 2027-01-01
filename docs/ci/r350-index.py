import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- 1. index-tail.md：表末补第 349 行 ----------
P1 = ROOT / 'docs/rounds/index-tail.md'
ROW = ('| 349 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
       '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-349.md`、`docs/rounds/sums-audit.md` | '
       '索引两页接上第 348 行（补记页表行一百九十九 → 二百条、主索引份数句到「Round 36 到 Round 348，共三百一十三份」）；'
       '站点三页一笔：map 补第 348 行、到 133,373，两段表后句一起推到 348 与 347，'
       'now 四卡换 348–345、台账句到 `round-348.md` / 三百一十三份 / 一百九十九条 / 156,279 字节 / 第 348 行、到 22,072，'
       '首页 `Latest` 补 R348 一段、到 58,972；四份描述型台账按现量口径收口到 452,351；'
       '末者建档 4,284，另在对账页表末补 R349 一行，并将阅读地图上一轮末段误抄的索引段改回 R348。'
       '这一轮的坑有四处：份数句改到「三百一十三份」后全页仍住三枚（新表行里又写回「三百一十二份」），按两枚写必红；'
       '首页 `round-347` 在 `Latest` 那段零命中、两枚全在末行 href 与链接文字上；'
       '`publish-checks.md` 与 `site-nav-audit.md` 里上一轮的合计各带一枚，断言「改前零命中」必红；'
       '短链总账的合计在第二行与 §六 末段各住一枚，计数按二写。 |')

t = P1.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 156279, len(t.encode())
assert t.count('| 349 |') == 0
L = t.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| 348 | 站点 ')]
assert len(i) == 1, i
j = i[0]
assert L[j + 1] == ''
assert L[j + 2].startswith('> 订正')
L.insert(j + 1, ROW)
t1 = '\n'.join(L)
assert t1.count('| 349 |') == 1
assert t1.endswith('\n')
print('index-tail', 156279, '->', len(t1.encode()), 'row', len(ROW.encode()))

# ---------- 2. rounds/README.md：份数句、段尾续段、表末补行 ----------
P2 = ROOT / 'docs/rounds/README.md'
OLD = 'Round 36 到 Round 348，共三百一十三份'
NEW = 'Round 36 到 Round 349，共三百一十四份'
SEG = (' Round 349 六笔数据、两仓：索引两页接上第 348 行、到 156,279 与 162,419（`e073e95`），份数句到三百一十三份；'
       '站点三页一笔到 133,373 / 22,072 / 58,972（`75b1701`），map 补第 348 行、两段表后句一起推到 348 与 347，now 四卡换 348–345；'
       '四份描述型台账按现量口径分两支收口到 452,351（`10d6d03` / `28ebd83`），建档 4,284（`b857267`），'
       '另在对账页表末补 R349 一行（`477a376`）。另记：份数句改到「三百一十三份」后全页仍住三枚（新表行里又写回「三百一十二份」）；'
       '首页 `round-347` 在 `Latest` 那段零命中、两枚全在末行 href 与链接文字上；'
       '`publish-checks.md` 与 `site-nav-audit.md` 里上一轮的合计各带一枚；短链总账的合计在第二行与 §六 末段各住一枚，计数按二写。')
TROW = ('| 349 | 2027-01-01 | [round-349.md](round-349.md) | 索引两页接上第 348 行：补记页 154,960 → 156,279、'
        '主索引 161,217 → 162,419、份数句到三百一十三份 | 站点三页一笔：map 132,265 → 133,373、now 22,054 → 22,072、'
        'index 58,280 → 58,972；四份台账 91,116 / 61,314 / 104,293 / 58,468；十六页合计 452,351（现量口径） | '
        '`e073e95` `75b1701` `10d6d03` `28ebd83` `b857267` `477a376` |')

r = P2.read_text()
assert len(r.encode()) == 162419, len(r.encode())
assert r.count('三百一十四份') == 0
assert r.count('三百一十三份') == 3
assert r.count('| 349 |') == 0
M = r.split('\n')
k = [x for x, l in enumerate(M) if OLD in l]
assert len(k) == 1, k
k = k[0]
assert M[k].endswith('各住一枚。')
M[k] = M[k].replace(OLD, NEW) + SEG
n = [x for x, l in enumerate(M) if l.startswith('| 348 | 2027-01-01 |')]
assert len(n) == 1, n
n = n[0]
assert M[n + 1] == ''
assert M[n + 2].startswith('<p align="center">')
M.insert(n + 1, TROW)
r1 = '\n'.join(M)
assert r1.count('三百一十四份') == 1
assert r1.count('三百一十三份') == 5
assert r1.count('| 349 |') == 1
assert r1.endswith('\n')
print('README', 162419, '->', len(r1.encode()), 'seg', len(SEG.encode()), 'row', len(TROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

P1.write_text(t1)
P2.write_text(r1)
