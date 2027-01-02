import hashlib
import os
import sys

PC = 'docs/publish-checks.md'
INV = 'docs/shortlink-inventory.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_PC = 158558
EXPECT_INV = 85069

pc = open(PC, encoding='utf-8').read()
inv = open(INV, encoding='utf-8').read()
assert len(pc.encode()) == 156156, len(pc.encode())
assert len(inv.encode()) == 84410, len(inv.encode())

P = pc.split('\n')
assert len(P) == 868, len(P)
assert P[857] == '### Round 411', P[857]
assert P[856].startswith('十六页合计按现量相加：510,565 → 512,503'), P[856][:40]
assert P[865].startswith('十六页合计按现量相加：512,503 → 514,537'), P[865][:40]
assert P[866] == '' and P[867] == '', (len(P[866]), len(P[867]))

HEAD = '### Round 413'
INDEX_PARA = (
    '索引两页 `30d8464`（载荷 `bcd6f85`：`docs/ci/r413-index.py` 与 runner '
    '`.github/workflows/r413-index.yml` 同笔，`paths` 指 runner 自身路径）：'
    '补记页 215,934 → 217,839（第 408 行 995 字节、第 409 行 908 字节，各连换行 996 与 909，'
    '两行插在订正条之前那一处空行上，表体数据行 258 → 260，末行第 409 行）；'
    '主索引 199,573 → 200,612（份数句改「Round 36 到 Round 408，共三百七十四份」，'
    '表体接 `| 408 |` 569 字节与 `| 409 |` 468 字节两行）。'
)
SITE_PARA = (
    '站点三页 `d8a025f`（载荷 `ef1fe2c`，runner `.github/workflows/r413-site.yml` 与载荷同笔）：'
    '`map.html` 173,575 → 174,848（第 407 行 616 字节、第 408 行 655 字节，各连换行 617 与 656，'
    '两行插在 `</table>` 之前、标签随两行从第 584 行下移到 586）；'
    '`now.html` 21,756 → 21,774（四张卡换到 412–409，新的 431 与 516 与 434 与 516 合计 1,897，'
    '被挤掉的 434 与 516 与 434 与 495 合计 1,879，多 18 字节；'
    '台账句五处换字逐位等长，一句 412 进、412 出）；'
    '`index.html` 81,272 → 81,947（`Latest` 段续 675 字节，尾句与 href 一并推到 `round-412`）。'
)
FIX_PARA = (
    '另补一处：R413 那支站点载荷的表后句与链尾其实没换成。它将 `M2[586]` 当成表后句，'
    '可插入两行之后 `</table>` 正在第 586 行，表后句已经顺到第 587 行，改的是不存在的串，静默跳过；'
    '字节又正好对上（173,575 + 616+1 + 655+1 = 174,848），当时没看出来。'
    '本轮续一支 `ci/r414-mapfix.py`（`4c043a1` → 数据 `dc93760`）：'
    '`map.html` 174,848 → 174,916（+68：句首「第 406 行」换「第 408 行」等长，'
    '链尾续「第 407 行是 Round 411 补的，第 408 行是 Round 412 补的，」两条小句 68 字节），'
    '表已排到第 408 行、链尾也到第 408 行。'
)
STRUCT_PARA = (
    '结构数照旧现量：`map.html` 的 `<tr><td>` 418 → 420（行首起始 294 → 296），'
    '「表已排到第」仍只一处，`<table` 与 `</table>` 各四处；`now.html` 卡片仍四张，序为 412–409；'
    '十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。'
)
TOTAL_PARA = (
    '十六页合计按现量相加：514,537 → 516,571（三页 276,603 → 278,637，增 2,034：'
    '`map.html` 1,341、`now.html` 18、`index.html` 675；其余十三页一个字节没动）。'
    '这一笔是十六页合计第一次过 516,000。'
)

P = P[:866] + [HEAD, '', INDEX_PARA, '', SITE_PARA, '', FIX_PARA, '', STRUCT_PARA, '', TOTAL_PARA, '', '']
pc_new = '\n'.join(P)

I = inv.split('\n')
assert len(I) == 294, len(I)
assert I[2].startswith('时点：Round 411（2027-01-02）'), I[2][:30]
assert '页面合计 514,537 字节' in I[2]
assert I[10] == '| `map.html` | 173,575 | 24 | 22 |', I[10]
assert I[13] == '| `now.html` | 21,756 | 26 | 24 |', I[13]
assert I[15] == '| `index.html` | 81,272 | 19 | 18 |', I[15]
assert I[291].startswith('- Round 411 索引与站点两笔先后落地后合到 514,537'), I[291][:40]
assert I[292] == '' and I[293] == ''

I[2] = I[2].replace('时点：Round 411（2027-01-02）', '时点：Round 413（2027-01-02）')
I[2] = I[2].replace('页面合计 514,537 字节', '页面合计 516,571 字节')
I[10] = '| `map.html` | 174,916 | 24 | 22 |'
I[13] = '| `now.html` | 21,774 | 26 | 24 |'
I[15] = '| `index.html` | 81,947 | 19 | 18 |'

BULLET = (
    '- Round 413 索引与站点两笔先后落地后合到 516,503，R414 又修 `map.html` 的表后句到 516,571'
    '（索引 `30d8464`、站点 `d8a025f`，表后句修正 `dc93760`）：'
    '`map.html` 接上第 407、408 两行（616 与 655 字节）到 174,848，'
    'R414 再将句首修到「第 408 行」、链尾续两条小句 68 字节到 174,916；'
    '`now.html` 四张卡换到 412–409，新的四张（1,897）比被挤掉的四张（1,879）多 18 字节，'
    '台账句五处换字逐位等长，整页净涨 18 到 21,774；'
    '`index.html` 的 `Latest` 段续 675 字节到 81,947；'
    '处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'
)
I = I[:292] + ['', BULLET] + I[292:]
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
