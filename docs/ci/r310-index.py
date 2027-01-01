# r310 index pages: tail row 309 + main index count sentence, paragraph, table row
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
MAIN = ROOT / 'docs/rounds/README.md'

NEWROW = "| 309 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-309.md` | 索引两页接上第 308 行（补记页表行一百五十八 → 一百五十九条、主索引份数句推到 Round 308 / 二百七十三份），「维护口径」这一轮未添；站点三页一笔：map 补第 308 行、到 91,843、表后句改到 308 并注明这一行是 R309 补的，now 四卡换 305–308、台账句到 `round-308.md` / 一百五十九条 / 十万二千七百二十字节 / 第 308 行、到 21,823，首页 `Latest` 补 R308 一段、到 34,604；四份描述型台账分两支收口到 386,204；末者建档。这一轮干跑里逮住一处计数时机坑：先删掉 `round-304.md` 那一行再去数卡片，四张只剩三张，断言得说清站在删前还是删后 | index-tail 101,341 → 102,720、主索引 114,610 → 115,673 · `934a793`；map 90,877 → 91,843、now 21,807 → 21,823、index 34,038 → 34,604 · `cc60375`；核对单 43,815 → 44,545、短链总账 35,826 → 36,451 · `c737c6d`；阅读地图 77,430 → 78,116、导航审计 28,884 → 29,496 · `f40d82e`；round-309 新建 2,711 · `3745ff5` |"

NEWMAIN = "| 309 | 2027-01-01 | [round-309.md](round-309.md) | 索引两页接上第 308 行：补记页 101,341 → 102,720、主索引 114,610 → 115,673、份数句到二百七十三份（`934a793`）；站点三页一笔，map 接上第 308 行、到 91,843，now 四卡换 305–308、到 21,823，首页补 R308 一段、到 34,604（`cc60375`），十六页合计 386,204；四份描述型台账分两支收口（`c737c6d` / `f40d82e`），建档 2,711（`3745ff5`）；第六节轮次表补第 308 行。这一轮在干跑里逮住一处计数时机错：先删后数，数的是另一件事。 |"

PARA = " Round 309 用五笔数据将第 308 行接上、四份台账收口到 386,204，一条没红；三页里 map 长 966 字节、index 长 566、now 只长 16。这一轮在干跑里逮住一处计数时机错：站点载荷先删掉 `round-304.md` 那一行再去数卡片，四张只剩三张，断言得说清站在删前还是删后；另把表后句的改法定下来——同一行两处含同一个短句时，链式一次改完再验终值。"

t = TAIL.read_text(encoding='utf-8')
L = t.split('\n')
hits = [i for i, l in enumerate(L) if l.startswith('| 308 | 站点 ')]
assert len(hits) == 1, ('tail anchor', len(hits))
i = hits[0]
assert L[i + 1] == '', ('tail next line not blank', repr(L[i + 1]))
assert NEWROW not in t
L.insert(i + 1, NEWROW)
t2 = '\n'.join(L)
assert t2.count('\n| 309 | 站点 ') == 1
assert t2.count('\n| 308 | 站点 ') == 1
assert len(L) == len(t.split('\n')) + 1

m = MAIN.read_text(encoding='utf-8')
M = m.split('\n')
assert M[18].startswith('Round 36 到 Round 308，共二百七十三份'), repr(M[18][:40])
assert m.count('Round 36 到 Round 308，共二百七十三份') == 1
assert 'Round 309 用五笔数据' not in m
M[18] = M[18].replace('Round 36 到 Round 308，共二百七十三份', 'Round 36 到 Round 309，共二百七十四份') + PARA
rows = [i for i, l in enumerate(M) if l.startswith('| 308 | 2027-01-01 |')]
assert len(rows) == 1, ('main table anchor', len(rows))
r = rows[0]
assert M[r + 1] == '', ('main table next line not blank', repr(M[r + 1][:40]))
M.insert(r + 1, NEWMAIN)
m2 = '\n'.join(M)
assert m2.count('Round 36 到 Round 309，共二百七十四份') == 1
assert m2.count('\n| 309 | 2027-01-01 |') == 1
assert m2.count(PARA) == 1
print('tail', len(t.encode()), '->', len(t2.encode()))
print('main', len(m.encode()), '->', len(m2.encode()))
if os.environ.get('DRY'):
    sys.exit(0)
TAIL.write_text(t2, encoding='utf-8')
MAIN.write_text(m2, encoding='utf-8')