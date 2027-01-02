import hashlib
import os
import sys

RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'
SU = 'docs/rounds/sums-audit.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_RM = 126798
EXPECT_NA = 84960
EXPECT_SU = 8059
GONE = '03420be'
NEWN = 'dc93760'
PC_NEW = 158558
INV_NEW = 85069

rm = open(RM, encoding='utf-8').read()
na = open(NA, encoding='utf-8').read()
su = open(SU, encoding='utf-8').read()
assert len(rm.encode()) == 126088, len(rm.encode())
assert len(na.encode()) == 83964, len(na.encode())
assert len(su.encode()) == 7913, len(su.encode())

R = rm.split('\n')
assert len(R) == 523, len(R)
assert R[4].startswith('表里的字节数是 2027-01-02 当轮（Round 411）的 `wc -c` 实测值'), R[4][:40]
assert R[12].startswith('| 首页 | `index.html` | 81,272 | `' + GONE + '` |'), R[12][:50]
assert R[19].startswith('| Map | `map.html` | 173,575 | `' + GONE + '` |'), R[19][:50]
assert R[20].startswith('| Now | `now.html` | 21,756 | `' + GONE + '` |'), R[20][:50]
assert R[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 199,573 字节 | 一轮一行，表体止于第 406 行 |', R[50]
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 215,934 字节，表行二百五十八条'), R[51][:60]
assert R[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 406 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |', R[52]
assert '（156,156 字节）' in R[54] and '（84,410 字节）' in R[54]
assert R[520].startswith('Round 411 索引与站点各一笔'), R[520][:30]
assert R[521] == '' and R[522] == ''

R[4] = R[4].replace('（Round 411）', '（Round 413）')
R[12] = R[12].replace('| 81,272 |', '| 81,947 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[19] = R[19].replace('| 173,575 |', '| 174,916 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[20] = R[20].replace('| 21,756 |', '| 21,774 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[50] = R[50].replace('199,573 字节', '200,612 字节').replace('表体止于第 406 行', '表体止于第 408 行')
R[51] = (R[51].replace('215,934 字节', '217,839 字节')
         .replace('表行二百五十八条', '表行二百六十条')
         .replace('数据 153–407', '数据 153–409'))
R[52] = R[52].replace('表体止于第 406 行', '表体止于第 408 行')
R[54] = R[54].replace('（156,156 字节）', '（%s 字节）' % format(PC_NEW, ',')).replace(
    '（84,410 字节）', '（%s 字节）' % format(INV_NEW, ','))

RM_TAIL = (
    'Round 413 索引与站点各一笔（索引 `30d8464`、站点 `d8a025f`），R414 又补修 `map.html` 表后句（`dc93760`）：'
    '补记页 215,934 → 217,839、主索引 199,573 → 200,612，表体止于第 409 行、表行二百六十条，份数句到三百七十四份；'
    '站点三页到 174,848 / 21,774 / 81,947，`map.html` 表后句与链尾没跟着换（R413 改的是不存在的串、字节正好对上），'
    'R414 修到「第 408 行」并续两条小句 68 字节，页面到 174,916；'
    '十六页 516,571（三页 278,637，第一次过 516,000）；'
    '这一笔同时将五份描述型台账推到 R413 截面，'
    '其中核对单到 158,558、短链总账到 85,069，另三份随本页同笔换值。'
)
R = R[:521] + ['', RM_TAIL] + R[521:]
rm_new = '\n'.join(R)

N = na.split('\n')
assert len(N) == 269, len(N)
assert N[10] == '| `index.html` | 81,272 | 16 | — |', N[10]
assert N[17].startswith('| `map.html` | 173,575 | 12 | —'), N[17][:40]
assert N[17].endswith('，R411 补第 405 行（记 R409）与第 406 行（记 R410）） |'), N[17][-60:]
assert N[20] == '| `now.html` | 21,756 | 11 | — （首页写作 `./`） |', N[20]
assert N[55].endswith('R411 复算 514,537（三页净涨 2,034：`map.html` 1,339、`now.html` 23、`index.html` 672）。'), N[55][-120:]
assert N[266].startswith('Round 411 索引与站点两笔'), N[266][:30]
assert N[267] == '' and N[268] == ''

N[10] = '| `index.html` | 81,947 | 16 | — |'
N[17] = N[17].replace('| 173,575 |', '| 174,916 |')
N[17] = N[17].replace(
    '，R411 补第 405 行（记 R409）与第 406 行（记 R410）） |',
    '，R411 补第 405 行（记 R409）与第 406 行（记 R410），R413 补第 407 行（记 R411）与第 408 行（记 R412）） |')
N[20] = '| `now.html` | 21,774 | 11 | — （首页写作 `./`） |'
N[55] = N[55] + ('R413 复算 516,503（三页净涨 1,966：`map.html` 1,273、`now.html` 18、`index.html` 675），'
                 'R414 修表后句再涨 68 到 516,571（`map.html` 到 174,916）。')

NA_TAIL = (
    'Round 413 索引与站点两笔（索引 `30d8464`、站点 `d8a025f`）：'
    '`map.html` 接上第 407、408 两行（616 与 655 字节）到 174,848，`</table>` 随两行下移到第 586 行；'
    '`now.html` 四张卡换到 412–409，新的四张（1,897）比被挤掉的四张（1,879）多 18 字节，'
    '台账句五处换字逐位等长，整页净涨 18 到 21,774；'
    '`index.html` 的 `Latest` 段续 675 字节到 81,947。'
    'R413 那支载荷将 `M2[586]` 当成表后句（插入后 `</table>` 正占第 586 行、表后句已顺到 587），'
    '改的是不存在的串、静默跳过，字节又正好对上，直到本轮才发现；'
    'R414 补 `ci/r414-mapfix.py`（`4c043a1` → 数据 `dc93760`）修句首到「第 408 行」、链尾续 68 字节到 174,916。'
)
N = N[:267] + ['', NA_TAIL] + N[267:]
na_new = '\n'.join(N)

S = su.split('\n')
assert len(S) == 112, len(S)
assert S[83] == '| R411 | `03420be` | 81,272 | 173,575 | 21,756 | 514,537 | 514,537 | 0 |', S[83]
assert S[84] == '', S[84]
ROW1 = '| R413 | `d8a025f` | 81,947 | 174,848 | 21,774 | 516,503 | 516,503 | 0 |'
ROW2 = '| R414 | `dc93760` | 81,947 | 174,916 | 21,774 | 516,571 | 516,571 | 0 |'
S = S[:84] + [ROW1, ROW2] + S[84:]
su_new = '\n'.join(S)

for name, old, new in (('rm', rm, rm_new), ('na', na, na_new), ('su', su, su_new)):
    print('%s %d -> %d %+d' % (name, len(old.encode()), len(new.encode()), len(new.encode()) - len(old.encode())))
print('rows %d + %d' % (len(ROW1.encode()), len(ROW2.encode())))
if DRY:
    for k, v in (('rm', rm_new), ('na', na_new), ('su', su_new)):
        print('sha1 %s' % k, hashlib.sha1(v.encode()).hexdigest()[:10])
    sys.exit(0)

assert len(rm_new.encode()) == EXPECT_RM, len(rm_new.encode())
assert len(na_new.encode()) == EXPECT_NA, len(na_new.encode())
assert len(su_new.encode()) == EXPECT_SU, len(su_new.encode())
open(RM, 'w', encoding='utf-8').write(rm_new)
open(NA, 'w', encoding='utf-8').write(na_new)
open(SU, 'w', encoding='utf-8').write(su_new)
print('written')
