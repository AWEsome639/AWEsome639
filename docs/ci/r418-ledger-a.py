import hashlib
import os
import sys

PC = 'docs/publish-checks.md'
INV = 'docs/shortlink-inventory.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_PC = 163053
EXPECT_INV = 86152

pc = open(PC, encoding='utf-8').read()
inv = open(INV, encoding='utf-8').read()
assert len(pc.encode()) == 160728, len(pc.encode())
assert len(inv.encode()) == 85611, len(inv.encode())

P = pc.split('\n')
assert len(P) == 890, len(P)
assert P[877] == '### Round 415', P[877]
assert P[887].startswith('十六页合计按现量相加：516,571 → 518,982'), P[887][:40]
assert P[888] == '' and P[889] == '', (len(P[888]), len(P[889]))

HEAD = '### Round 417'
INDEX_PARA = (
    '索引两页 `e5c0956`（载荷 `b3fed2b`：`docs/ci/r417-index.py` 与 runner '
    '`.github/workflows/r417-index.yml` 同笔，`paths` 指 runner 自身路径）：'
    '补记页 219,875 → 221,873（第 412 行 1,038 字节、第 413 行 958 字节，各连换行 1,039 与 959，'
    '两行插在订正条之前那一处空行上，表体数据行 262 → 264，末行第 413 行）；'
    '主索引 201,755 → 202,866（份数句改「Round 36 到 Round 412，共三百七十八份」，'
    '表体接 `| 412 |` 528 字节与 `| 413 |` 581 字节两行）。'
)
SITE_PARA = (
    '站点三页 `01cf1ca`（载荷 `16097df`，runner `.github/workflows/r417-site.yml` 与载荷同笔）：'
    '`map.html` 176,498 → 178,090（第 411 行 662 字节、第 412 行 860 字节，各连换行 663 与 861，'
    '两行插在 `</table>` 之前，标签随两行从第 588 行下移到 590；表后句句首换「第 412 行」、链尾续 68 字节）；'
    '`now.html` 21,849 → 21,936（四张卡进 416 与 415 两张，539 与 495；退掉 412 与 411 两张，431 与 516，'
    '合计 947，净涨 87 字节；台账句五处换字逐位等长）；'
    '`index.html` 82,701 → 83,455（`Latest` 段续 R415 与 R416 两段，374 与 380 共 754 字节，'
    '尾句与 href 一并推到 `round-416`）。'
)
NOTE_PARA = (
    '另记两处：这一轮之前夹着一支纯台账笔（Round 416，将五份描述型台账推到 R415 截面，'
    '另将 `round-415.md` 两处「415–412」等长改成「414–411」），它不动站点，所以本页没有它的章头；'
    '此外补记页新行里那种 `M.count(...)` 的反斜杠单引号，内联进推送参数要双写一层、容易少写，'
    '改双引号可以绕开，但会改出口字节，须重跑干跑重新取 EXPECT。'
)
STRUCT_PARA = (
    '结构数照旧现量：`map.html` 的 `<tr><td>` 422 → 424（行首起始 298 → 300），'
    '「表已排到第」仍只一处、落点从第 589 行到第 591 行，`<table` 与 `</table>` 各四处、末个 `</table>` 从第 588 行到 590；'
    '`now.html` 卡片仍四张，序为 416–413；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。'
)
TOTAL_PARA = (
    '十六页合计按现量相加：518,982 → 521,415（三页 281,048 → 283,481，增 2,433：'
    '`map.html` 1,592、`now.html` 87、`index.html` 754；其余十三页一个字节没动）。'
    '这一笔是十六页合计第一次过 521,000。'
)

P = P[:888] + [HEAD, '', INDEX_PARA, '', SITE_PARA, '', NOTE_PARA, '', STRUCT_PARA, '', TOTAL_PARA, '', '']
pc_new = '\n'.join(P)

I = inv.split('\n')
assert len(I) == 298, len(I)
assert I[2].startswith('时点：Round 415（2027-01-02）'), I[2][:30]
assert '页面合计 518,982 字节' in I[2]
assert I[10] == '| `map.html` | 176,498 | 24 | 22 |', I[10]
assert I[13] == '| `now.html` | 21,849 | 26 | 24 |', I[13]
assert I[15] == '| `index.html` | 82,701 | 19 | 18 |', I[15]
assert I[295].startswith('- Round 415 索引与站点两笔先后落地后合到 518,982'), I[295][:40]
assert I[296] == '' and I[297] == ''

I[2] = I[2].replace('时点：Round 415（2027-01-02）', '时点：Round 417（2027-01-02）')
I[2] = I[2].replace('页面合计 518,982 字节', '页面合计 521,415 字节')
I[10] = '| `map.html` | 178,090 | 24 | 22 |'
I[13] = '| `now.html` | 21,936 | 26 | 24 |'
I[15] = '| `index.html` | 83,455 | 19 | 18 |'

BULLET = (
    '- Round 417 索引与站点两笔先后落地后合到 521,415（索引 `e5c0956`、站点 `01cf1ca`）：'
    '`map.html` 接上第 411、412 两行（662 与 860 字节）到 178,090，表后句与链尾一并推到「第 412 行」；'
    '`now.html` 四张卡进 416 与 415 两张（539 与 495），退掉 412 与 411 两张（431 与 516，合计 947），'
    '净涨 87 字节到 21,936；'
    '`index.html` 的 `Latest` 段续 R415 与 R416 两段共 754 字节到 83,455；'
    '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'
)
I = I[:296] + [BULLET, ''] + I[297:]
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
