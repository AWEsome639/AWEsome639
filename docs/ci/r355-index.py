import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

NEW_TAIL = '| 354 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-354.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 353 行（补记页表行二百零三 → 二百零四条、主索引份数句到「Round 36 到 Round 353，共三百一十八份」）；站点三页一笔：map 补第 353 行、到 138,862，两段表后句一起推到 353 与 352，now 四卡换 353–350、台账句到 `round-353.md` / 三百一十八份 / 二百零四条 / 十六万二千七百字节 / 第 353 行、到 22,082，首页 `Latest` 补 R353 一段、到 62,016；四份描述型台账按现量口径收口到 460,894；末者建档 5,113，另在对账页表末补 R354 一行。这一轮的坑有三处：份数句与合计常数都猜小，改前真值分别是三枚与两枚，照一枚写必红；首页「旧名改指后全页归零」这条这回真值就是零，与 R352 的一正好相反，只能逐轮现量；建档表里的合计与增量初写 5,503 与 +72，真值是 5,504 与 +73（七十三含换行），同长替换 `ls-tree` 看不出，得另推一小片改字。 |'

NEW_ROW = '| 354 | 2027-01-01 | [round-354.md](round-354.md) | 索引两页接上第 353 行：补记页 161,295 → 162,700、主索引 167,753 → 169,186、份数句到三百一十八份 | 站点三页一笔：map 137,768 → 138,862、now 22,083 → 22,082、index 61,387 → 62,016；四份台账 99,460 / 64,109 / 107,116 / 61,103；十六页合计 460,894（现量口径） | `d0dd6f2` `0afd6d0` `fb02771` `ddb3bf0` `17472a9` `3742d66` |'

TAIL_SEG = ' Round 354 六笔数据、两仓：索引两页接上第 353 行、到 162,700 与 169,186（`d0dd6f2`），份数句到三百一十八份；站点三页一笔到 138,862 / 22,082 / 62,016（`0afd6d0`），map 补第 353 行、两段表后句一起推到 353 与 352，now 四卡换 353–350；四份描述型台账按现量口径分两支收口到 460,894（`fb02771` / `ddb3bf0`），建档 5,113（`17472a9`），另在对账页表末补 R354 一行（`3742d66`），并追一小片修正把建档表里的合计改成 5,504 与 +73。另记：「三百一十六份」改前真值三枚、`457,460` 两枚，两处常数照一枚写都会红；首页新段仍没引旧档案名，归零断言真值就是零；建档表里的合计与增量初写 5,503 与 +72，真值 5,504 与 +73，同长替换 `ls-tree` 看不出、只能 `git show` 读字。'

s = TAIL.read_text()
assert s.endswith('\n')
b0 = len(s.encode())
assert b0 == 162700, b0
L = s.split('\n')
assert len(L) == 242
i = 212
assert L[i].startswith('| 353 | 站点 ')
assert len(L[i].encode()) == 1404
assert L[i + 1] == ''
assert L[i + 2].startswith('> 订正')
assert s.count('| 354 | 站点 ') == 0
L.insert(i + 1, NEW_TAIL)
t = '\n'.join(L)
b1 = len(t.encode())
print('index-tail', b0, '->', b1, 'newline', len(NEW_TAIL.encode()))

r = IDX.read_text()
assert r.endswith('\n')
c0 = len(r.encode())
assert c0 == 169186, c0
M = r.split('\n')
assert len(M) == 463
assert M[18].startswith('Round 36 到 Round 353，共三百一十八份')
assert r.count('三百一十九份') == 0
M[18] = M[18].replace('Round 36 到 Round 353，共三百一十八份', 'Round 36 到 Round 354，共三百一十九份', 1)
assert M[18].endswith('删掉即过。')
M[18] = M[18] + TAIL_SEG
assert M[339].startswith('| 353 | 2027-01-01 | [round-353.md]')
assert len(M[339].encode()) == 433
assert M[340] == ''
M.insert(340, NEW_ROW)
u = '\n'.join(M)
c1 = len(u.encode())
print('README', c0, '->', c1, 'seg', len(TAIL_SEG.encode()), 'row', len(NEW_ROW.encode()))
for k in ['三百一十九份', '三百一十八份', '三百一十七份', '三百一十六份', '460,894', '459,172']:
    print(' count', k, u.count(k))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t)
IDX.write_text(u)
