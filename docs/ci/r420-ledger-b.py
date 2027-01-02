import hashlib
import os
import sys

RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'
SU = 'docs/rounds/sums-audit.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_RM = 128620
EXPECT_NA = 87603
EXPECT_SU = 8278
GONE = '01cf1ca'
NEWN = 'f511aec'
PC_NEW = 165464
INV_NEW = 86759

rm = open(RM, encoding='utf-8').read()
na = open(NA, encoding='utf-8').read()
su = open(SU, encoding='utf-8').read()
assert len(rm.encode()) == 128038, len(rm.encode())
assert len(na.encode()) == 86709, len(na.encode())
assert len(su.encode()) == 8205, len(su.encode())

R = rm.split('\n')
assert len(R) == 529, len(R)
assert R[4].startswith('表里的字节数是 2027-01-02 当轮（Round 417）的 `wc -c` 实测值'), R[4][:40]
assert R[12].startswith('| 首页 | `index.html` | 83,455 | `' + GONE + '` |'), R[12][:50]
assert R[19].startswith('| Map | `map.html` | 178,090 | `' + GONE + '` |'), R[19][:50]
assert R[20].startswith('| Now | `now.html` | 21,936 | `' + GONE + '` |'), R[20][:50]
assert R[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 202,866 字节 | 一轮一行，表体止于第 412 行 |', R[50]
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 221,873 字节，表行二百六十四条'), R[51][:60]
assert R[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 412 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |', R[52]
assert '（163,053 字节）' in R[54] and '（86,152 字节）' in R[54]
assert R[526].startswith('Round 417 索引与站点各一笔'), R[526][:30]
assert R[527] == '' and R[528] == ''

R[4] = R[4].replace('（Round 417）', '（Round 419）')
R[12] = R[12].replace('| 83,455 |', '| 84,274 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[19] = R[19].replace('| 178,090 |', '| 179,651 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[20] = R[20].replace('| 21,936 |', '| 21,979 |').replace('`' + GONE + '`', '`' + NEWN + '`')
R[50] = R[50].replace('202,866 字节', '203,968 字节').replace('表体止于第 412 行', '表体止于第 414 行')
R[51] = (R[51].replace('221,873 字节', '223,703 字节')
         .replace('表行二百六十四条', '表行二百六十六条')
         .replace('数据 153–413', '数据 153–415'))
R[52] = R[52].replace('表体止于第 412 行', '表体止于第 414 行')
R[54] = R[54].replace('（163,053 字节）', '（%s 字节）' % format(PC_NEW, ',')).replace(
    '（86,152 字节）', '（%s 字节）' % format(INV_NEW, ','))

RM_TAIL = (
    'Round 419 索引与站点各一笔（索引 `effabba`、站点 `f511aec`）：'
    '补记页 221,873 → 223,703、主索引 202,866 → 203,968，表体止于第 415 行、表行二百六十六条，份数句到三百八十份；'
    '站点三页到 179,651 / 21,979 / 84,274，`map.html` 表后句推到「第 414 行」并补一句 68 字节，'
    '`now.html` 四卡换 418–415；'
    '十六页 523,838（三页 285,904，第一次过 523,000）；'
    '这一笔同时将五份描述型台账推到 R419 截面，'
    '其中核对单到 165,464、短链总账到 86,759，另三份随本页同笔换值。'
)
R = R[:528] + [RM_TAIL, ''] + R[528:]
rm_new = '\n'.join(R)

N = na.split('\n')
assert len(N) == 275, len(N)
assert N[10] == '| `index.html` | 83,455 | 16 | — |', N[10]
assert N[17].startswith('| `map.html` | 178,090 | 12 | —'), N[17][:40]
assert N[17].endswith('，R417 补第 411 行（记 R415）与第 412 行（记 R416）） |'), N[17][-60:]
assert N[20] == '| `now.html` | 21,936 | 11 | — （首页写作 `./`） |', N[20]
assert N[55].endswith('R417 复算 521,415（三页净涨 2,433：`map.html` 1,592、`now.html` 87、`index.html` 754）。'), N[55][-120:]
assert N[272].startswith('Round 417 索引与站点两笔'), N[272][:30]
assert N[273] == '' and N[274] == ''

N[10] = '| `index.html` | 84,274 | 16 | — |'
N[17] = N[17].replace('| 178,090 |', '| 179,651 |')
N[17] = N[17].replace(
    '，R417 补第 411 行（记 R415）与第 412 行（记 R416）） |',
    '，R417 补第 411 行（记 R415）与第 412 行（记 R416），'
    'R419 补第 413 行（记 R417）与第 414 行（记 R418）） |')
N[20] = '| `now.html` | 21,979 | 11 | — （首页写作 `./`） |'
N[55] = N[55] + ('R419 复算 523,838（三页净涨 2,423：`map.html` 1,561、`now.html` 43、`index.html` 819）。')

NA_TAIL = (
    'Round 419 索引与站点两笔（索引 `effabba`、站点 `f511aec`）：'
    '`map.html` 接上第 413、414 两行（656 与 835 字节）到 179,651，`</table>` 随两行下移到第 592 行，'
    '表后句句首推到「第 414 行」，又在链尾前补一句 68 字节；'
    '`now.html` 四张卡进 418 与 417 两张（576 与 495），退掉 414 与 413 两张（530 与 495），'
    '卡片净涨 46、台账句短 3，整页净涨 43 到 21,979；'
    '`index.html` 的 `Latest` 段续 R417 与 R418 两段共 819 字节到 84,274。'
    '这一轮仍是「先改句子、再插行」：先改第 593 行的句首与链尾，'
    '再从末尾 `</table>` 的下标处插两行，末了回查新数字与 `count(表已排到第) == 1`，一次就过。'
)
N = N[:274] + [NA_TAIL, ''] + N[274:]
na_new = '\n'.join(N)

S = su.split('\n')
assert len(S) == 116, len(S)
assert S[86] == '| R415 | `c30ca6c` | 82,701 | 176,498 | 21,849 | 518,982 | 518,982 | 0 |', S[86]
assert S[87] == '| R417 | `01cf1ca` | 83,455 | 178,090 | 21,936 | 521,415 | 521,415 | 0 |', S[87]
assert S[88] == '', S[88]
ROW1 = '| R419 | `f511aec` | 84,274 | 179,651 | 21,979 | 523,838 | 523,838 | 0 |'
S = S[:88] + [ROW1] + S[88:]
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
