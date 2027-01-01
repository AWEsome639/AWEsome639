import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW = ('| 348 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
       '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
       '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-348.md`、`docs/rounds/sums-audit.md` | '
       '索引两页接上第 347 行（补记页表行一百九十八 → 一百九十九条、主索引份数句推到 Round 348 / 三百一十三份）；'
       '站点三页一笔：map 补第 347 行、到 132,265，两段表后句一起推到 347 与 346，'
       'now 四卡换 348–345、台账句到 `round-347.md` / 三百一十二份 / 一百九十八条 / 154,960 字节 / 第 347 行、到 22,054，'
       '首页 `Latest` 补 R347 一段、到 58,280；四份描述型台账按现量口径收口到 450,533；'
       '末者建档 3,850，另在对账页表末补 R348 一行。这一轮的坑有四处：'
       '两段表后句改完字节相等（2,970 对 2,970），拿「改后必须与改前不同」断言第二段必红；'
       '卡片扫描若写 `range(k+1, k+200)`、越过文件尾会抛 IndexError，范围取 `len(N)`；'
       '份数句「三百一十二份」在主索引住三枚（份数句、新挂那段、表行），按两枚写会红；'
       '短链总账的「页面合计 N 字节」在第二行、与 §六 末段各住一枚，全页计数按二写。')

NEWLINE = (' Round 348 六笔数据、两仓：索引两页接上第 347 行、到 154,960 与 161,217（`0c99a27`），份数句到三百一十三份；'
           '站点三页一笔到 132,265 / 22,054 / 58,280（`41173b1`），map 补第 347 行、两段表后句一起推到 347 与 346，'
           'now 四卡换 348–345；四份描述型台账按现量口径分两支收口到 450,533（`179684a` / `c1af171`），'
           '建档 3,850（`c58cb2d`），另在对账页表末补 R348 一行（`f9508d2`）。'
           '另记：两段表后句改完字节相等（2,970 对 2,970）、拿「改后必须与改前不同」断言必红；'
           '卡片扫描越过文件尾会抛 IndexError、范围取 `len(N)`；「三百一十二份」在主索引住三枚；'
           '短链总账的合计在第二行与 §六 末段各住一枚。')

RAW = '| 348 | 2027-01-01 | [round-348.md](round-348.md) | 索引两页接上第 347 行：补记页 153,602 → 154,960、主索引 159,899 → 161,217、份数句到三百一十三份 | 站点三页一笔：map 131,150 → 132,265、now 22,066 → 22,054、index 57,567 → 58,280；四份台账 89,451 / 60,653 / 103,642 / 57,580；十六页合计 450,533（现量口径） | `0c99a27` `41173b1` `179684a` `c1af171` `c58cb2d` `f9508d2` |'

# ---- index-tail.md ----
s = TAIL.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 154960, len(s.encode())
L = s.split('\n')
j = [k for k, l in enumerate(L) if l.startswith('| 347 | 站点 ')]
assert len(j) == 1, j
j = j[0]
assert len(L[j].encode()) == 1357, len(L[j].encode())
assert L[j + 1] == ''
assert L[j + 2].startswith('> 订正')
L.insert(j + 1, ROW)
tail_out = '\n'.join(L)
assert tail_out.count('| 348 |') == 1
assert tail_out.count('三百一十三份') == 1
assert tail_out.endswith('\n')

# ---- rounds/README.md ----
r = IDX.read_text()
assert r.endswith('\n')
assert len(r.encode()) == 161217, len(r.encode())
assert r.count('三百一十二份') == 3, r.count('三百一十二份')
assert r.count('三百一十三份') == 0
M = r.split('\n')
assert M[18].startswith('Round 36 到 Round 347，共三百一十二份')
M[18] = M[18].replace('Round 36 到 Round 347，共三百一十二份',
                      'Round 36 到 Round 348，共三百一十三份', 1)
M[18] = M[18] + NEWLINE
k = [i for i, l in enumerate(M) if l.startswith('| 347 | 2027-01-01 | [round-347.md]')]
assert len(k) == 1, k
k = k[0]
assert M[k + 1] == ''
M.insert(k + 1, RAW)
idx_out = '\n'.join(M)
assert idx_out.count('三百一十三份') == 3, idx_out.count('三百一十三份')
assert idx_out.count('三百一十二份') == 3, idx_out.count('三百一十二份')
assert idx_out.count('| 348 | 2027-01-01') == 1
assert idx_out.endswith('\n')

print('index-tail', 154960, '->', len(tail_out.encode()), 'row', len(ROW.encode()))
print('readme', 161217, '->', len(idx_out.encode()),
      'seg', len(NEWLINE.encode()), 'row', len(RAW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(tail_out)
IDX.write_text(idx_out)
