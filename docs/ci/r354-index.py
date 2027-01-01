import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

NEW_TAIL = '| 353 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-353.md`、`docs/rounds/sums-audit.md` | 索引两页接上第 352 行（补记页表行二百零二 → 二百零三条、主索引份数句到「Round 36 到 Round 352，共三百一十七份」）；站点三页一笔：map 补第 352 行、到 137,768，两段表后句一起推到 352 与 351，now 四卡换 352–349、台账句到 `round-352.md` / 三百一十七份 / 二百零三条 / 十六万一千二百九十五字节 / 第 352 行、到 22,083，首页 `Latest` 补 R352 一段、到 61,387；四份描述型台账按现量口径收口到 459,172；末者建档 4,933，另在对账页表末补 R353 一行。这一轮的坑有四处：补记页的数据行只住四个管道、表头仍是五个，照表头写计数断言必红；份数句改到「三百一十六份」后全页仍住三枚、`457,460` 仍住两枚，两处常数都猜小；首页新段没引旧档案名，「旧名改指后全页归零」这回真值就是零、按一写会红；建档表里的合计与增量初写 5,430 与 +72，真值是 5,431 与 +73（七十三为含换行的字节），同长替换 `ls-tree` 看不出、只能另推一小片改字。 |'

NEW_ROW = '| 353 | 2027-01-01 | [round-353.md](round-353.md) | 索引两页接上第 352 行：补记页 160,007 → 161,295、主索引 166,292 → 167,753、份数句到三百一十七份 | 站点三页一笔：map 136,669 → 137,768、now 22,095 → 22,083、index 60,762 → 61,387；四份台账 97,750 / 63,615 / 106,692 / 60,634；十六页合计 459,172（现量口径） | `bf19a79` `2a3ce53` `7e1ad33` `cc3dfc3` `fc18204` `3306b49` |'

TAIL_SEG = ' Round 353 六笔数据、两仓：索引两页接上第 352 行、到 161,295 与 167,753（`bf19a79`），份数句到三百一十七份；站点三页一笔到 137,768 / 22,083 / 61,387（`2a3ce53`），map 补第 352 行、两段表后句一起推到 352 与 351，now 四卡换 352–349；四份描述型台账按现量口径分两支收口到 459,172（`7e1ad33` / `cc3dfc3`），建档 4,933（`fc18204`），另在对账页表末补 R353 一行（`3306b49`），并追一小片修正（`49d2518`）把建档表里的合计与增量改成 5,431 与 +73。另记：「三百一十六份」在改前真值三枚（份数句、新表行、新段各一）、`457,460` 两枚，两处常数照一枚写都会红；本轮首页新段没有引用旧档案名，于是「旧名改指后全页归零」这条真值就是零，与 R352 的情形正好相反，断言须逐轮现量；站点载荷里误留了一行自相矛盾的断言（同一个量既等又不等），干跑即红，删掉即过。'

# ---------- index-tail ----------
s = TAIL.read_text()
assert s.endswith('\n')
b0 = len(s.encode())
assert b0 == 161295, b0
L = s.split('\n')
i = 211
assert L[i].startswith('| 352 | 站点 ')
assert L[i + 1] == ''
assert L[i + 2].startswith('> 订正')
assert len(L[i].encode()) == 1287
assert s.count('| 353 | 站点 ') == 0
L.insert(i + 1, NEW_TAIL)
t = '\n'.join(L)
b1 = len(t.encode())
print('index-tail', b0, '->', b1, 'newline', len(NEW_TAIL.encode()))

# ---------- README ----------
r = IDX.read_text()
assert r.endswith('\n')
c0 = len(r.encode())
assert c0 == 167753, c0
M = r.split('\n')
assert M[18].startswith('Round 36 到 Round 352，共三百一十七份')
assert r.count('三百一十七份') == 1
assert r.count('三百一十六份') == 3
assert r.count('三百一十八份') == 0
M[18] = M[18].replace('Round 36 到 Round 352，共三百一十七份', 'Round 36 到 Round 353，共三百一十八份')
assert M[18].endswith('按一枚写必红。')
M[18] = M[18] + TAIL_SEG
assert M[338].startswith('| 352 | 2027-01-01 | [round-352.md]')
assert len(M[338].encode()) == 433
assert M[339] == ''
M.insert(339, NEW_ROW)
u = '\n'.join(M)
c1 = len(u.encode())
print('README', c0, '->', c1, 'seg', len(TAIL_SEG.encode()), 'row', len(NEW_ROW.encode()))
print('counts 三百一十八份', u.count('三百一十八份'), '三百一十七份', u.count('三百一十七份'), '三百一十六份', u.count('三百一十六份'))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t)
IDX.write_text(u)
