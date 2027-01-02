import hashlib
import os
import sys

PC = 'docs/publish-checks.md'
INV = 'docs/shortlink-inventory.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_PC = 153925
EXPECT_INV = 83718

pc = open(PC, encoding='utf-8').read()
inv = open(INV, encoding='utf-8').read()
assert len(pc.encode()) == 151753, len(pc.encode())
assert len(inv.encode()) == 82968, len(inv.encode())

P = pc.split('\n')
assert len(P) == 850, len(P)
assert P[839] == '### Round 407', P[839]
assert P[847].startswith('十六页合计按现量相加：508,635 → 510,565'), P[847][:40]
assert P[848] == '' and P[849] == '', (len(P[848]), len(P[849]))

HEAD = '### Round 409'
INDEX_PARA = (
    '索引两页 `11c6025`（载荷 `378898e`：`docs/ci/r409-index.py` 与 runner '
    '`.github/workflows/r409-index.yml` 同笔，`paths` 指 runner 自身路径）：'
    '补记页 212,183 → 214,047（第 404 行 954 字节、第 405 行 908 字节，各连换行 955 与 909，'
    '两行插在订正条之前那一处空行上，表体数据行 254 → 256，末行第 405 行）；'
    '主索引 197,551 → 198,549（份数句改「Round 36 到 Round 404，共三百七十份」，'
    '表体接 `| 404 |` 531 字节与 `| 405 |` 468 字节两行）。'
)
SITE_PARA = (
    '站点三页 `03bd91e`（载荷 `5d07940`，runner `.github/workflows/r409-site.yml` 与载荷同笔）：'
    '`map.html` 170,918 → 172,236（第 403 行 595 字节、第 404 行 653 字节，各连换行 596 与 654，'
    '两行插在 `</table>` 之前、标签随两行从第 580 行下移到 582；'
    '表后那句首句从「表已排到第 402 行」修到「第 404 行」，'
    '链尾又续 68 字节「第 403 行是 Round 407 补的，第 404 行是 Round 408 补的，」）；'
    '`now.html` 21,733 → 21,733（四张卡换到 408–405，新两张 434 与 495 '
    '与被挤掉的两张（434 与 495）逐位等长，整组净零；台账句五处替换里「三百七十」换「三百七十二」多三字节、'
    '「二十一万二千一百八十三」换「二十一万四千零四十七」少三字节，相抵仍是 409 字节：'
    '`round-408.md`、三百七十二份、二百五十三条、二十一万四千零四十七字节、第 405 行，整页净零）；'
    '`index.html` 79,980 → 80,600（`Latest` 段续 620 字节，R407 段与 R408 段，尾句与 href 一并推到 `round-408`）。'
)
STRUCT_PARA = (
    '结构数照旧现量：`map.html` 的 `<tr><td>` 414 → 416（行首起始 290 → 292），'
    '「表已排到第」仍只一处，`<table` 与 `</table>` 各四处；`now.html` 卡片仍四张，序为 408–405；'
    '十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。'
)
TOTAL_PARA = (
    '十六页合计按现量相加：510,565 → 512,503（三页 272,631 → 274,569，增 1,938：'
    '`map.html` 1,318、`now.html` 0、`index.html` 620；其余十三页一个字节没动）。'
    '这一笔是十六页合计第一次过 512,000。'
)

P = P[:848] + [HEAD, '', INDEX_PARA, '', SITE_PARA, '', STRUCT_PARA, '', TOTAL_PARA, '', '']
pc_new = '\n'.join(P)

I = inv.split('\n')
assert len(I) == 290, len(I)
assert I[2].startswith('时点：Round 407（2027-01-02）'), I[2][:30]
assert '页面合计 510,565 字节' in I[2]
assert I[10] == '| `map.html` | 170,918 | 24 | 22 |', I[10]
assert I[13] == '| `now.html` | 21,733 | 26 | 24 |', I[13]
assert I[15] == '| `index.html` | 79,980 | 19 | 18 |', I[15]
assert I[287].startswith('- Round 407 索引与站点两笔先后落地后合到 510,565'), I[287][:40]
assert I[288] == '' and I[289] == ''

I[2] = I[2].replace('时点：Round 407（2027-01-02）', '时点：Round 409（2027-01-02）')
I[2] = I[2].replace('页面合计 510,565 字节', '页面合计 512,503 字节')
I[10] = '| `map.html` | 172,236 | 24 | 22 |'
I[15] = '| `index.html` | 80,600 | 19 | 18 |'

BULLET = (
    '- Round 409 索引与站点两笔先后落地后合到 512,503（索引 `11c6025`、站点 `03bd91e`）：'
    '`map.html` 接上第 403、404 两行（595 与 653 字节）到 172,236，另续链尾 68 字节，'
    '表后首句修到「第 404 行」，`</table>` 随两行下移到第 582 行；'
    '`now.html` 四张卡换到 408–405、新两张 434 与 495 与被挤掉的两张逐位等长，'
    '台账句五处替换里「三百七十」换「三百七十二」多三字节、'
    '「二十一万二千一百八十三」换「二十一万四千零四十七」少三字节，整页净零仍在 21,733；'
    '`index.html` 的 `Latest` 段续 620 字节（R407 段与 R408 段）到 80,600；'
    '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'
)
I = I[:288] + ['', BULLET] + I[288:]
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
