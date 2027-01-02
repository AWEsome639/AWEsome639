import hashlib
import os
import sys

PC = 'docs/publish-checks.md'
INV = 'docs/shortlink-inventory.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_PC = 156156
EXPECT_INV = 84410

pc = open(PC, encoding='utf-8').read()
inv = open(INV, encoding='utf-8').read()
assert len(pc.encode()) == 153925, len(pc.encode())
assert len(inv.encode()) == 83718, len(inv.encode())

P = pc.split('\n')
assert len(P) == 859, len(P)
assert P[848] == '### Round 409', P[848]
assert P[856].startswith('十六页合计按现量相加：510,565 → 512,503'), P[856][:40]
assert P[857] == '' and P[858] == '', (len(P[857]), len(P[858]))

HEAD = '### Round 411'
INDEX_PARA = (
    '索引两页 `484a76e`（载荷 `657caf2`：`docs/ci/r411-index.py` 与 runner '
    '`.github/workflows/r411-index.yml` 同笔，`paths` 指 runner 自身路径）：'
    '补记页 214,047 → 215,934（第 406 行 977 字节、第 407 行 908 字节，各连换行 978 与 909，'
    '两行插在订正条之前那一处空行上，表体数据行 256 → 258，末行第 407 行）；'
    '主索引 198,549 → 199,573（份数句改「Round 36 到 Round 406，共三百七十二份」，'
    '表体接 `| 406 |` 551 字节与 `| 407 |` 468 字节两行）。'
)
SITE_PARA = (
    '站点三页 `03420be`（载荷 `2ae5c49`，runner `.github/workflows/r411-site.yml` 与载荷同笔）：'
    '`map.html` 172,236 → 173,575（第 405 行 616 字节、第 406 行 653 字节，各连换行 617 与 654，'
    '两行插在 `</table>` 之前、标签随两行从第 582 行下移到 584；'
    '表后那句首句从「表已排到第 404 行」修到「第 406 行」，'
    '链尾又续 68 字节「第 405 行是 Round 409 补的，第 406 行是 Round 410 补的，」）；'
    '`now.html` 21,733 → 21,756（四张卡换到 410–407，新两张 434 与 516 '
    '比被挤掉的两张（435 与 495，合计 930）多 20 字节，'
    '台账句里三处换字另加 3 字节：「三百七十二」写「三百七十四」、「二百五十五条」写「第二百五十七条」'
    '是将中文数字换了位序、字节不变，「二十一万四千零四十七」换「二十一万五千九百三十四」多一字节，'
    '`round-409.md` 换 `round-410.md` 等长，整页净涨 23）；'
    '`index.html` 80,600 → 81,272（`Latest` 段 62,977 → 63,649，续 R409 段与 R410 段，'
    '尾句与 href 一并推到 `round-410`，那一行仍是 133 字节）。'
)
STRUCT_PARA = (
    '结构数照旧现量：`map.html` 的 `<tr><td>` 416 → 418（行首起始 292 → 294），'
    '「表已排到第」仍只一处，`<table` 与 `</table>` 各四处；`now.html` 卡片仍四张，序为 410–407；'
    '十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。'
)
TOTAL_PARA = (
    '十六页合计按现量相加：512,503 → 514,537（三页 274,569 → 276,603，增 2,034：'
    '`map.html` 1,339、`now.html` 23、`index.html` 672；其余十三页一个字节没动）。'
    '这一笔是十六页合计第一次过 514,000。'
)

P = P[:857] + [HEAD, '', INDEX_PARA, '', SITE_PARA, '', STRUCT_PARA, '', TOTAL_PARA, '', '']
pc_new = '\n'.join(P)

I = inv.split('\n')
assert len(I) == 292, len(I)
assert I[2].startswith('时点：Round 409（2027-01-02）'), I[2][:30]
assert '页面合计 512,503 字节' in I[2]
assert I[10] == '| `map.html` | 172,236 | 24 | 22 |', I[10]
assert I[13] == '| `now.html` | 21,733 | 26 | 24 |', I[13]
assert I[15] == '| `index.html` | 80,600 | 19 | 18 |', I[15]
assert I[289].startswith('- Round 409 索引与站点两笔先后落地后合到 512,503'), I[289][:40]
assert I[290] == '' and I[291] == ''

I[2] = I[2].replace('时点：Round 409（2027-01-02）', '时点：Round 411（2027-01-02）')
I[2] = I[2].replace('页面合计 512,503 字节', '页面合计 514,537 字节')
I[10] = '| `map.html` | 173,575 | 24 | 22 |'
I[13] = '| `now.html` | 21,756 | 26 | 24 |'
I[15] = '| `index.html` | 81,272 | 19 | 18 |'

BULLET = (
    '- Round 411 索引与站点两笔先后落地后合到 514,537（索引 `484a76e`、站点 `03420be`）：'
    '`map.html` 接上第 405、406 两行（616 与 653 字节）到 173,575，另续链尾 68 字节，'
    '表后首句修到「第 406 行」，`</table>` 随两行下移到第 584 行；'
    '`now.html` 四张卡换到 410–407、新两张 434 与 516 比被挤掉的两张（930）多 20 字节，'
    '台账句三处换字另加 3 字节，整页净涨 23 到 21,756，这是这一刻起卡片与台账句都不再有净零的轮次；'
    '`index.html` 的 `Latest` 段续 672 字节（R409 段与 R410 段）到 81,272；'
    '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'
)
I = I[:290] + ['', BULLET] + I[290:]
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
