import hashlib
import os
import sys

RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'
SU = 'docs/rounds/sums-audit.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_RM = 128038
EXPECT_NA = 86710
EXPECT_SU = 8205
GONE = 'c30ca6c'
NEWN = '01cf1ca'
PC_NEW = 163053
INV_NEW = 86152

rm = open(RM, encoding='utf-8').read()
na = open(NA, encoding='utf-8').read()
su = open(SU, encoding='utf-8').read()
assert len(rm.encode()) == 127418, len(rm.encode())
assert len(na.encode()) == 85839, len(na.encode())
assert len(su.encode()) == 8132, len(su.encode())

R = rm.split('\n')
assert len(R) == 527, len(R)
assert R[4].startswith('表里的字节数是 2027-01-02 当轮（Round 415）的 `wc -c` 实测值'), R[4][:40]
assert R[12].startswith('| 首页 | `index.html` | 82,701 | `' + GONE + '` |'), R[12][:50]
assert R[19].startswith('| Map | `map.html` | 176,498 | `' + GONE + '` |'), R[19][:50]
assert R[20].startswith('| Now | `now.html` | 21,849 | `' + GONE + '` |'), R[20][:50]
assert R[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 201,755 字节 | 一轮一行，表体止于第 410 行 |', R[50]
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 219,875 字节，表行二百六十二条'), R[51][:60]
assert R[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 410 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |', R[52]
assert '（160,728 字节）' in R[54] and '（85,611 字节）' in R[54]
assert R[524].startswith('Round 415 索引与站点各一笔'), R[524][:30]
assert R[525] == '' and R[526] == ''

R[4] = R[4].replace('（Round 415）', '（Round 417）')
R[12] = R[12].replace('| 82,701 |', '| 83,455 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[19] = R[19].replace('| 176,498 |', '| 178,090 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[20] = R[20].replace('| 21,849 |', '| 21,936 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[50] = R[50].replace('201,755 字节', '202,866 字节').replace('表体止于第 410 行', '表体止于第 412 行')
R[51] = (R[51].replace('219,875 字节', '221,873 字节')
         .replace('表行二百六十二条', '表行二百六十四条')
         .replace('数据 153–411', '数据 153–413'))
R[52] = R[52].replace('表体止于第 410 行', '表体止于第 412 行')
R[54] = R[54].replace('（160,728 字节）', '（%s 字节）' % format(PC_NEW, ',')).replace(
    '（85,611 字节）', '（%s 字节）' % format(INV_NEW, ','))

RM_TAIL = (
    'Round 417 索引与站点各一笔（索引 `e5c0956`、站点 `01cf1ca`）：'
    '补记页 219,875 → 221,873、主索引 201,755 → 202,866，表体止于第 413 行、表行二百六十四条，份数句到三百七十八份；'
    '站点三页到 178,090 / 21,936 / 83,455，`map.html` 表后句与链尾一并推到「第 412 行」'
    '（这一轮仍按「先改句子、再插行」的次序做，一次过）；'
    '十六页 521,415（三页 283,481，第一次过 521,000）；'
    '这一笔同时将五份描述型台账推到 R417 截面，'
    '其中核对单到 163,053、短链总账到 86,152，另三份随本页同笔换值。'
)
R = R[:525] + ['', RM_TAIL, ''] + R[526:]
rm_new = '\n'.join(R)

N = na.split('\n')
assert len(N) == 273, len(N)
assert N[10] == '| `index.html` | 82,701 | 16 | — |', N[10]
assert N[17].startswith('| `map.html` | 176,498 | 12 | —'), N[17][:40]
assert N[17].endswith('，R415 补第 409 行（记 R413）与第 410 行（记 R414）） |'), N[17][-60:]
assert N[20] == '| `now.html` | 21,849 | 11 | — （首页写作 `./`） |', N[20]
assert N[55].endswith('R415 复算 518,982（三页净涨 2,411：`map.html` 1,582、`now.html` 75、`index.html` 754）。'), N[55][-120:]
assert N[270].startswith('Round 415 索引与站点两笔'), N[270][:30]
assert N[271] == '' and N[272] == ''

N[10] = '| `index.html` | 83,455 | 16 | — |'
N[17] = N[17].replace('| 176,498 |', '| 178,090 |')
N[17] = N[17].replace(
    '，R415 补第 409 行（记 R413）与第 410 行（记 R414）） |',
    '，R415 补第 409 行（记 R413）与第 410 行（记 R414），R417 补第 411 行（记 R415）与第 412 行（记 R416）） |')
N[20] = '| `now.html` | 21,936 | 11 | — （首页写作 `./`） |'
N[55] = N[55] + ('R417 复算 521,415（三页净涨 2,433：`map.html` 1,592、`now.html` 87、`index.html` 754）。')

NA_TAIL = (
    'Round 417 索引与站点两笔（索引 `e5c0956`、站点 `01cf1ca`）：'
    '`map.html` 接上第 411、412 两行（662 与 860 字节）到 178,090，`</table>` 随两行下移到第 590 行，'
    '表后句句首换「第 412 行」、链尾续 68 字节；'
    '`now.html` 四张卡进 416 与 415 两张（539 与 495），退掉 412 与 411 两张（431 与 516），'
    '台账句五处换字逐位等长，整页净涨 87 到 21,936；'
    '`index.html` 的 `Latest` 段续 R415 与 R416 两段共 754 字节到 83,455。'
    '这一轮仍是「先改句子、再插行」：先在第 589 行改句首与链尾，'
    '再从末尾 `</table>` 的下标处插两行，末了回查新数字与 `count(TAIL_NEW) == 1`，一次就过。'
)
N = N[:270] + [NA_TAIL, '', ''] + N[270:]
na_new = '\n'.join(N)

S = su.split('\n')
assert len(S) == 115, len(S)
assert S[86] == '| R415 | `c30ca6c` | 82,701 | 176,498 | 21,849 | 518,982 | 518,982 | 0 |', S[86]
assert S[87] == '', S[87]
ROW1 = '| R417 | `01cf1ca` | 83,455 | 178,090 | 21,936 | 521,415 | 521,415 | 0 |'
S = S[:87] + [ROW1] + S[87:]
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
