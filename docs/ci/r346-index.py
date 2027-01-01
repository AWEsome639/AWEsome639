import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
READ = ROOT / 'docs/rounds/README.md'

ROW = ('| 345 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
       '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-345.md`、'
       '`docs/rounds/sums-audit.md` | 索引两页接上第 344 行（补记页表行一百九十五 → 一百九十六条、'
       '主索引份数句推到 Round 345 / 三百一十份）；站点三页一笔：map 补第 344 行、到 128,947，'
       '两段表后句一起推到 344 与 343，now 四卡换 344–341、台账句到 `round-344.md` / 三百零九份 / '
       '一百九十五条 / 150,918 字节 / 第 344 行、到 22,086，首页 `Latest` 补 R344 一段、到 56,165；'
       '四份描述型台账按现量口径收口到 445,132；末者建档 3,609，另在对账页表末补 R345 一行。'
       '这一轮的坑有四处：补记页那行又长了四十五字节（1,276 对 1,231），行宽须现量；'
       'map 两段表后句尾锚仍落在同一句「落点与一句话都取自」上、两段各住一枚，按行号分开改后各验一枚；'
       'now 台账句这回朝短里走、「十五万零九百一十八」比「十四万九千六百四十一」少一个汉字，'
       '页面净短 51 里有三字节出自它；主索引里「三百零九份」只住一枚，按两枚写会红。')

OLD_CNT = 'Round 36 到 Round 344，共三百零九份'
NEW_CNT = 'Round 36 到 Round 345，共三百一十份'

SEG = (' Round 345 六笔数据、两仓：索引两页接上第 344 行、到 150,918 与 157,529（`3c3f031`），'
       '份数句到三百零九份；站点三页一笔到 128,947 / 22,086 / 56,165（`e313d4c`），'
       'map 补第 344 行、两段表后句一起推到 344 与 343，now 四卡换 344–341；'
       '四份描述型台账按现量口径分两支收口到 445,132（`4df3105` / `2a98017`），'
       '建档 3,609（`3f308a2`），另在对账页表末补 R345 一行（`871f831`）。'
       '另记：补记页那行又长四十五字节，行宽须现量；map 两段表后句尾锚同句、按行号分开改后各验一枚；'
       'now 台账句朝短里走、净短 51 里有三字节出自它；主索引新的份数句只住一枚，按两枚写会红。')

TROW = ('| 345 | 2027-01-01 | [round-345.md](round-345.md) | '
        '索引两页接上第 344 行：补记页 149,641 → 150,918、主索引 156,379 → 157,529、份数句到三百一十份 | '
        '站点三页一笔：map 127,868 → 128,947、now 22,137 → 22,086、index 55,568 → 56,165；'
        '四份台账 84,328 / 58,855 / 101,692 / 55,490；十六页合计 445,132（现量口径） | '
        '`3c3f031` `e313d4c` `4df3105` `2a98017` `3f308a2` `871f831` |')

# --- index-tail ---
t = TAIL.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 150918, len(t.encode())
assert t.count('| 345 |') == 0
L = t.split('\n')
j = [k for k, l in enumerate(L) if l.startswith('| 344 | 站点 ')]
assert len(j) == 1, j
j = j[0]
assert L[j + 1] == ''
assert L[j + 2].startswith('> 订正（Round 284）')
L.insert(j + 1, ROW)
t2 = '\n'.join(L)
assert t2.count('| 345 |') == 1
assert t2.count('445,132') == 1
assert t2.endswith('\n')

# --- README ---
r = READ.read_text()
assert r.endswith('\n')
assert len(r.encode()) == 157529, len(r.encode())
R = r.split('\n')
assert R[18].count(OLD_CNT) == 1
R[18] = R[18].replace(OLD_CNT, NEW_CNT)
R[18] = R[18] + SEG
k = [i for i, l in enumerate(R) if l.startswith('| 344 | 2027-01-01 |')]
assert len(k) == 1, k
k = k[0]
assert R[k + 1] == ''
R.insert(k + 1, TROW)
r2 = '\n'.join(R)
assert r2.count(NEW_CNT) == 1
assert r2.count('| 345 | 2027-01-01 |') == 1
assert r2.count('`871f831`') == 2
assert r2.endswith('\n')

print('index-tail', 150918, '->', len(t2.encode()), 'row', len(ROW.encode()))
print('README', 157529, '->', len(r2.encode()), 'seg', len(SEG.encode()), 'trow', len(TROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(t2)
READ.write_text(r2)
