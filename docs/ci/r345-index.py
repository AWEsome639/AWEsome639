import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW = ('| 344 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
       '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-344.md`、'
       '`docs/rounds/sums-audit.md` | 索引两页接上第 343 行（补记页表行一百九十四 → 一百九十五条、'
       '主索引份数句推到 Round 344 / 三百零九份）；站点三页一笔：map 补第 343 行、到 127,868，'
       '两段表后句一起推到 343 与 342，now 四卡换 343–340、台账句到 `round-343.md` / 三百零八份 / '
       '一百九十四条 / 149,641 字节 / 第 343 行、到 22,137，首页 `Latest` 补 R343 一段、到 55,568；'
       '四份描述型台账按现量口径收口到 443,507；末者建档 3,835（另有一笔订正），另在对账页表末补 R344 一行。'
       '这一轮的坑有四处：补记页那行比上一轮长了两百字节（1,231 对 1,029），行宽须现量；'
       'map 两段表后句尾锚落在同一句「落点与一句话都取自」上、两段各住一枚，按行号分开改后各验一枚；'
       'now 台账句换的那个数多一个汉字，页面净长十二里有三字节出自它；'
       '主索引里新的份数句与新合计各住两枚，猜一会红。')

TROW = ('| 344 | 2027-01-01 | [round-344.md](round-344.md) | 索引两页接上第 343 行：'
        '补记页 148,409 → 149,641、主索引 155,099 → 156,379、份数句到三百零八份 | '
        '站点三页一笔：map 126,759 → 127,868、now 22,125 → 22,137、index 54,907 → 55,568；'
        '四份台账 82,532 / 58,188 / 101,044 / 54,844；十六页合计 443,507（现量口径） | '
        '`cfc06da` `edb4237` `47ba396` `b4d4035` `c0ce4a7` `76ba273` |')

SEG = (' Round 344 六笔数据、两仓：索引两页接上第 343 行、到 149,641 与 156,379（`cfc06da`），'
       '份数句到三百零八份；站点三页一笔到 127,868 / 22,137 / 55,568（`edb4237`），'
       'map 补第 343 行、两段表后句一起推到 343 与 342，now 四卡换 343–340；'
       '四份描述型台账按现量口径分两支收口到 443,507（`47ba396` / `b4d4035`），'
       '建档 3,835（`c0ce4a7`，另有一笔订正），另在对账页表末补 R344 一行（`76ba273`）。'
       '另记：补记页那行比上一轮长了两百字节，行宽须现量；map 两段表后句尾锚同句，按行号分开改后各验一枚；'
       'now 台账句换的那个数多一个汉字，净长十二里有三字节出自它。')

s = TAIL.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 149641, len(s.encode())
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| 343 | 站点 ')]
assert len(i) == 1, i
j = i[0]
assert L[j + 1] == ''
assert L[j + 2].startswith('> 订正（Round 284）')
assert s.count('| 344 |') == 0
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| 344 |') == 1
assert out.count('443,507') == 1
assert out.endswith('\n')
print('index-tail', 149641, '->', len(out.encode()), 'row', len(ROW.encode()))

t = IDX.read_text()
assert t.endswith('\n')
assert len(t.encode()) == 156379, len(t.encode())
N = t.split('\n')
old = 'Round 36 到 Round 343，共三百零八份'
assert N[18].count(old) == 1
N[18] = N[18].replace(old, 'Round 36 到 Round 344，共三百零九份')
assert N[18].count('Round 36 到 Round 344，共三百零九份') == 1
assert N[18].count('（`76ba273`）') == 0
assert N[18].endswith('22,139 → 22,125 的净短全由换卡出。')
N[18] = N[18] + SEG
assert N[18].count('（`76ba273`）') == 1
k = [i for i, l in enumerate(N) if l.startswith('| 343 | 2027-01-01 |')]
assert len(k) == 1, k
assert N[k[0] + 1] == ''
assert t.count('[round-344.md]') == 0
N.insert(k[0] + 1, TROW)
out2 = '\n'.join(N)
assert out2.count('| 344 | 2027-01-01 |') == 1
assert out2.count('三百零九份') == 1
assert out2.count('443,507') == 2
assert out2.endswith('\n')
print('rounds/README', 156379, '->', len(out2.encode()), 'row', len(TROW.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
IDX.write_text(out2)
