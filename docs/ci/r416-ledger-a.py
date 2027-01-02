import hashlib
import os
import sys

PC = 'docs/publish-checks.md'
INV = 'docs/shortlink-inventory.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_PC = 160728
EXPECT_INV = 85611

pc = open(PC, encoding='utf-8').read()
inv = open(INV, encoding='utf-8').read()
assert len(pc.encode()) == 158558, len(pc.encode())
assert len(inv.encode()) == 85069, len(inv.encode())

P = pc.split('\n')
assert len(P) == 879, len(P)
assert P[857] == '### Round 411', P[857]
assert P[866] == '### Round 413', P[866]
assert P[876].startswith('十六页合计按现量相加：514,537 → 516,571'), P[876][:40]
assert P[877] == '' and P[878] == '', (len(P[877]), len(P[878]))

HEAD = '### Round 415'
INDEX_PARA = (
    '索引两页 `1699682`（载荷 `b673bfa`：`docs/ci/r415-index.py` 与 runner '
    '`.github/workflows/r415-index.yml` 同笔，`paths` 指 runner 自身路径）：'
    '补记页 217,839 → 219,875（第 410 行 1,030 字节、第 411 行 1,004 字节，各连换行 1,031 与 1,005，'
    '两行插在订正条之前那一处空行上，表体数据行 260 → 262，末行第 411 行）；'
    '主索引 200,612 → 201,755（份数句改「Round 36 到 Round 410，共三百七十六份」，'
    '表体接 `| 410 |` 582 字节与 `| 411 |` 559 字节两行）。'
)
SITE_PARA = (
    '站点三页 `c30ca6c`（载荷 `5e511ec`，runner `.github/workflows/r415-site.yml` 与载荷同笔）：'
    '`map.html` 174,916 → 176,498（第 409 行 664 字节、第 410 行 848 字节，各连换行 665 与 849，'
    '两行插在 `</table>` 之前，标签随两行从第 586 行下移到 588；表后句句首换「第 410 行」、链尾续 68 字节）；'
    '`now.html` 21,774 → 21,849（四张卡进 414 与 413 两张，530 与 495；退掉 410 与 409 两张，434 与 516，'
    '合计 950，净涨 75 字节；台账句五处换字逐位等长）；'
    '`index.html` 81,947 → 82,701（`Latest` 段续 R413 与 R414 两段，374 与 380 共 754 字节，'
    '尾句与 href 一并推到 `round-414`）。'
)
NOTE_PARA = (
    '另记一处：这一笔头版站点载荷里有一句 `M.count(\'<tr><td>409</td>\') == 1`，写的人以为「表里已经有一行 409」；'
    '可这一轮正是来补它的，真值为零，干跑当场红。往后凡要断言计数，先 `python3 -c` 解一遍真值再写进脚本。'
)
STRUCT_PARA = (
    '结构数照旧现量：`map.html` 的 `<tr><td>` 420 → 422（行首起始 296 → 298），'
    '「表已排到第」仍只一处、落点从第 587 行到第 589 行，`<table` 与 `</table>` 各四处、末个 `</table>` 从第 586 行到第 588 行；'
    '`now.html` 卡片仍四张，序为 414–411；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。'
)
TOTAL_PARA = (
    '十六页合计按现量相加：516,571 → 518,982（三页 278,637 → 281,048，增 2,411：'
    '`map.html` 1,582、`now.html` 75、`index.html` 754；其余十三页一个字节没动）。'
    '这一笔是十六页合计第一次过 518,000。'
)

P = P[:877] + [HEAD, '', INDEX_PARA, '', SITE_PARA, '', NOTE_PARA, '', STRUCT_PARA, '', TOTAL_PARA, '', '']
pc_new = '\n'.join(P)

I = inv.split('\n')
assert len(I) == 296, len(I)
assert I[2].startswith('时点：Round 413（2027-01-02）'), I[2][:30]
assert '页面合计 516,571 字节' in I[2]
assert I[10] == '| `map.html` | 174,916 | 24 | 22 |', I[10]
assert I[13] == '| `now.html` | 21,774 | 26 | 24 |', I[13]
assert I[15] == '| `index.html` | 81,947 | 19 | 18 |', I[15]
assert I[293].startswith('- Round 413 索引与站点两笔先后落地后合到 516,503'), I[293][:40]
assert I[294] == '' and I[295] == ''

I[2] = I[2].replace('时点：Round 413（2027-01-02）', '时点：Round 415（2027-01-02）')
I[2] = I[2].replace('页面合计 516,571 字节', '页面合计 518,982 字节')
I[10] = '| `map.html` | 176,498 | 24 | 22 |'
I[13] = '| `now.html` | 21,849 | 26 | 24 |'
I[15] = '| `index.html` | 82,701 | 19 | 18 |'

BULLET = (
    '- Round 415 索引与站点两笔先后落地后合到 518,982（索引 `1699682`、站点 `c30ca6c`）：'
    '`map.html` 接上第 409、410 两行（664 与 848 字节）到 176,498，表后句与链尾一并推到「第 410 行」；'
    '`now.html` 四张卡进 414 与 413 两张（530 与 495），退掉 410 与 409 两张（434 与 516，合计 950），'
    '净涨 75 字节到 21,849；'
    '`index.html` 的 `Latest` 段续 R413 与 R414 两段共 754 字节到 82,701；'
    '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'
)
I = I[:294] + ['', BULLET] + I[294:]
inv_new = '\n'.join(I)

print('pc  %d -> %d %+d' % (len(pc.encode()), len(pc_new.encode()), len(pc_new.encode()) - len(pc.encode())))
print('inv %d -> %d %+d' % (len(inv.encode()), len(inv_new.encode()), len(inv_new.encode()) - len(inv.encode())))
if DRY:
    print('sha1 pc', hashlib.sha1(pc_new.encode()).hexdigest()[:10])
    print('sha1 inv', hashlib.sha1(inv_new.encode()).hexdigest()[:10])
    sys.exit(0)

assert len(pc_new.encode()) == EXPECT_PC, len(pc_new.encode())
assert len(inv_new.encode()) == EXPECT_INV, len(inv_new.encode())
open(PC, 'w', encoding='utf-8').write(pc_new)
open(INV, 'w', encoding='utf-8').write(inv_new)
print('written')
