import hashlib
import os
import sys

RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'
SU = 'docs/rounds/sums-audit.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_RM = 127418
EXPECT_NA = 85839
EXPECT_SU = 8132
GONE = 'dc93760'
NEWN = 'c30ca6c'
PC_NEW = 160728
INV_NEW = 85611

rm = open(RM, encoding='utf-8').read()
na = open(NA, encoding='utf-8').read()
su = open(SU, encoding='utf-8').read()
assert len(rm.encode()) == 126798, len(rm.encode())
assert len(na.encode()) == 84960, len(na.encode())
assert len(su.encode()) == 8059, len(su.encode())

R = rm.split('\n')
assert len(R) == 525, len(R)
assert R[4].startswith('表里的字节数是 2027-01-02 当轮（Round 413）的 `wc -c` 实测值'), R[4][:40]
assert R[12].startswith('| 首页 | `index.html` | 81,947 | `' + GONE + '` |'), R[12][:50]
assert R[19].startswith('| Map | `map.html` | 174,916 | `' + GONE + '` |'), R[19][:50]
assert R[20].startswith('| Now | `now.html` | 21,774 | `' + GONE + '` |'), R[20][:50]
assert R[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 200,612 字节 | 一轮一行，表体止于第 408 行 |', R[50]
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 217,839 字节，表行二百六十条'), R[51][:60]
assert R[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 408 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |', R[52]
assert '（158,558 字节）' in R[54] and '（85,069 字节）' in R[54]
assert R[522].startswith('Round 413 索引与站点各一笔'), R[522][:30]
assert R[523] == '' and R[524] == ''

R[4] = R[4].replace('（Round 413）', '（Round 415）')
R[12] = R[12].replace('| 81,947 |', '| 82,701 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[19] = R[19].replace('| 174,916 |', '| 176,498 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[20] = R[20].replace('| 21,774 |', '| 21,849 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[50] = R[50].replace('200,612 字节', '201,755 字节').replace('表体止于第 408 行', '表体止于第 410 行')
R[51] = (R[51].replace('217,839 字节', '219,875 字节')
         .replace('表行二百六十条', '表行二百六十二条')
         .replace('数据 153–409', '数据 153–411'))
R[52] = R[52].replace('表体止于第 408 行', '表体止于第 410 行')
R[54] = R[54].replace('（158,558 字节）', '（%s 字节）' % format(PC_NEW, ',')).replace(
    '（85,069 字节）', '（%s 字节）' % format(INV_NEW, ','))

RM_TAIL = (
    'Round 415 索引与站点各一笔（索引 `1699682`、站点 `c30ca6c`）：'
    '补记页 217,839 → 219,875、主索引 200,612 → 201,755，表体止于第 411 行、表行二百六十二条，份数句到三百七十六份；'
    '站点三页到 176,498 / 21,849 / 82,701，`map.html` 表后句与链尾一并推到「第 410 行」'
    '（这一轮按「先改句子、再插行」的次序做，一次过）；'
    '十六页 518,982（三页 281,048，第一次过 518,000）；'
    '这一笔同时将五份描述型台账推到 R415 截面，'
    '其中核对单到 160,728、短链总账到 85,611，另三份随本页同笔换值。'
)
R = R[:523] + ['', RM_TAIL] + R[523:]
rm_new = '\n'.join(R)

N = na.split('\n')
assert len(N) == 271, len(N)
assert N[10] == '| `index.html` | 81,947 | 16 | — |', N[10]
assert N[17].startswith('| `map.html` | 174,916 | 12 | —'), N[17][:40]
assert N[17].endswith('，R413 补第 407 行（记 R411）与第 408 行（记 R412）） |'), N[17][-60:]
assert N[20] in ('| `now.html` | 21,849 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,774 | 11 | — （首页写作 `./`） |'), N[20]
assert N[55].endswith('R414 修表后句再涨 68 到 516,571（`map.html` 到 174,916）。'), N[55][-120:]
assert N[268].startswith('Round 413 索引与站点两笔'), N[268][:30]
assert N[269] == '' and N[270] == ''

N[10] = '| `index.html` | 82,701 | 16 | — |'
N[17] = N[17].replace('| 174,916 |', '| 176,498 |')
N[17] = N[17].replace(
    '，R413 补第 407 行（记 R411）与第 408 行（记 R412）） |',
    '，R413 补第 407 行（记 R411）与第 408 行（记 R412），R415 补第 409 行（记 R413）与第 410 行（记 R414）） |')
N[20] = '| `now.html` | 21,849 | 11 | — （首页写作 `./`） |'
N[55] = N[55] + ('R415 复算 518,982（三页净涨 2,411：`map.html` 1,582、`now.html` 75、`index.html` 754）。')

NA_TAIL = (
    'Round 415 索引与站点两笔（索引 `1699682`、站点 `c30ca6c`）：'
    '`map.html` 接上第 409、410 两行（664 与 848 字节）到 176,498，`</table>` 随两行下移到第 588 行，'
    '表后句句首换「第 410 行」、链尾续 68 字节；'
    '`now.html` 四张卡进 414 与 413 两张（530 与 495），退掉 410 与 409 两张（434 与 516），'
    '台账句五处换字逐位等长，整页净涨 75 到 21,849；'
    '`index.html` 的 `Latest` 段续 R413 与 R414 两段共 754 字节到 82,701。'
    '这一轮按「先改句子、再插行」的次序做：先在第 587 行改句首与链尾，'
    '再从末尾 `</table>` 的下标处插两行，末了回查新数字与 `count(TAIL_NEW) == 1`，一次就过。'
)
N = N[:269] + ['', NA_TAIL] + N[269:]
na_new = '\n'.join(N)

S = su.split('\n')
assert len(S) == 114, len(S)
assert S[85] == '| R414 | `dc93760` | 81,947 | 174,916 | 21,774 | 516,571 | 516,571 | 0 |', S[85]
assert S[86] == '', S[86]
ROW1 = '| R415 | `c30ca6c` | 82,701 | 176,498 | 21,849 | 518,982 | 518,982 | 0 |'
S = S[:86] + [ROW1] + S[86:]
su_new = '\n'.join(S)

for name, old, new in (('rm', rm, rm_new), ('na', na, na_new), ('su', su, su_new)):
    print('%s %d -> %d %+d' % (name, len(old.encode()), len(new.encode()), len(new.encode()) - len(old.encode())))
print('row %d' % len(ROW1.encode()))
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
