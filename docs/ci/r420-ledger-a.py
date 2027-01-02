import hashlib
import os
import sys

PC = 'docs/publish-checks.md'
INV = 'docs/shortlink-inventory.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_PC = 165464
EXPECT_INV = 86759

pc = open(PC, encoding='utf-8').read()
inv = open(INV, encoding='utf-8').read()
assert len(pc.encode()) == 163053, len(pc.encode())
assert len(inv.encode()) == 86152, len(inv.encode())

P = pc.split('\n')
assert len(P) == 901, len(P)
assert P[888] == '### Round 417', P[888]
assert P[898].startswith('十六页合计按现量相加：518,982 → 521,415'), P[898][:40]
assert P[899] == '' and P[900] == '', (len(P[899]), len(P[900]))

HEAD = '### Round 419'
INDEX_PARA = (
    '索引两页 `effabba`（载荷 `c919d5e`：`docs/ci/r419-index.py` 与 runner '
    '`.github/workflows/r419-index.yml` 同笔，`paths` 指 runner 自身路径）：'
    '补记页 221,873 → 223,703（第 414 行 890 字节、第 415 行 938 字节，各连换行 891 与 939，'
    '两行插在订正条之前那一处空行上，表体数据行 264 → 266，末行第 415 行）；'
    '主索引 202,866 → 203,968（份数句改「Round 36 到 Round 414，共三百八十份」，'
    '表体接 `| 414 |` 528 字节与 `| 415 |` 575 字节两行）。'
)
SITE_PARA = (
    '站点三页 `f511aec`（载荷 `bf83180`，runner `.github/workflows/r419-site.yml` 与载荷同笔）：'
    '`map.html` 178,090 → 179,651（第 413 行 656 字节、第 414 行 835 字节，各连换行 657 与 836，'
    '两行插在 `</table>` 之前，标签随两行从第 590 行下移到 592；表后句句首换「第 414 行」，'
    '又在「落点与一句话都取自各轮自己的档案」之前补一句 68 字节）；'
    '`now.html` 21,936 → 21,979（四张卡进 418 与 417 两张，576 与 495；退掉 414 与 413 两张，'
    '530 与 495，合计 1,025，卡片净涨 46；台账句末「…八十七」改「…零三」短 3 字节，整页净涨 43）；'
    '`index.html` 83,455 → 84,274（`Latest` 段续 R417 与 R418 两段共 819 字节，尾句与 href 一并推到 `round-418`）。'
)
NOTE_PARA = (
    '另记两处：这一笔补的是 R417、R418 两轮各自欠下的索引与站点各一笔——索引与站点同时落后两轮，'
    '所以章头一次跨两轮，索引数据先落库、站点再照新字节改台账句；'
    '建档那笔 `round-419.md` 4,787 字节与本机同长，sha1 却是 `fc9aaed016` 对本机 `9ca8d82d9b`，'
    '差在两处「把」写成了「将」，等长换字，按落库值记账即可，不必为对齐 sha 重推。'
)
STRUCT_PARA = (
    '结构数照旧现量：`map.html` 的 `<tr><td>` 424 → 426（行首起始 300 → 302），'
    '「表已排到第」仍只一处、落点从第 591 行到第 593 行，`<table` 与 `</table>` 各四处、'
    '末个 `</table>` 从第 590 行到 592；`now.html` 卡片仍四张，序为 418–415；'
    '十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。'
)
TOTAL_PARA = (
    '十六页合计按现量相加：521,415 → 523,838（三页 283,481 → 285,904，增 2,423：'
    '`map.html` 1,561、`now.html` 43、`index.html` 819；其余十三页一个字节没动）。'
    '这一笔是十六页合计第一次过 523,000。'
)

P = P[:900] + [HEAD, '', INDEX_PARA, '', SITE_PARA, '', NOTE_PARA, '', STRUCT_PARA, '', TOTAL_PARA, '', ''] + P[900:]
pc_new = '\n'.join(P)

I = inv.split('\n')
assert len(I) == 299, len(I)
assert I[2].startswith('时点：Round 417（2027-01-02）'), I[2][:30]
assert '页面合计 521,415 字节' in I[2]
assert I[10] == '| `map.html` | 178,090 | 24 | 22 |', I[10]
assert I[13] == '| `now.html` | 21,936 | 26 | 24 |', I[13]
assert I[15] == '| `index.html` | 83,455 | 19 | 18 |', I[15]
assert I[295].startswith('- Round 415 索引与站点两笔先后落地后合到 518,982'), I[295][:40]
assert I[296].startswith('- Round 417 索引与站点两笔先后落地后合到 521,415'), I[296][:40]
assert I[297] == '' and I[298] == ''

I[2] = I[2].replace('时点：Round 417（2027-01-02）', '时点：Round 419（2027-01-02）')
I[2] = I[2].replace('页面合计 521,415 字节', '页面合计 523,838 字节')
I[10] = '| `map.html` | 179,651 | 24 | 22 |'
I[13] = '| `now.html` | 21,979 | 26 | 24 |'
I[15] = '| `index.html` | 84,274 | 19 | 18 |'

BULLET = (
    '- Round 419 索引与站点两笔先后落地后合到 523,838（索引 `effabba`、站点 `f511aec`）：'
    '`map.html` 接上第 413、414 两行（656 与 835 字节）到 179,651，表后句句首推到「第 414 行」、'
    '又在链尾前补一句 68 字节；'
    '`now.html` 四张卡进 418 与 417 两张（576 与 495），退掉 414 与 413 两张（530 与 495，合计 1,025），'
    '卡片净涨 46、台账句短 3，整页净涨 43 到 21,979；'
    '`index.html` 的 `Latest` 段续 R417 与 R418 两段共 819 字节到 84,274；'
    '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'
)
I = I[:297] + ['', BULLET] + I[297:]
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
