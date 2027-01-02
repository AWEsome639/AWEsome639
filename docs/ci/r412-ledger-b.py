import hashlib
import os
import sys

RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'
SU = 'docs/rounds/sums-audit.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_RM = 126088
EXPECT_NA = 83964
EXPECT_SU = 7913
GONE = '03420be'
OLDN = '03bd91e'
PC_NEW = 156156
INV_NEW = 84410

rm = open(RM, encoding='utf-8').read()
na = open(NA, encoding='utf-8').read()
su = open(SU, encoding='utf-8').read()
assert len(rm.encode()) == 125490, len(rm.encode())
assert len(na.encode()) == 83188, len(na.encode())
assert len(su.encode()) == 7840, len(su.encode())

R = rm.split('\n')
assert len(R) == 521, len(R)
assert R[4].startswith('表里的字节数是 2027-01-02 当轮（Round 409）的 `wc -c` 实测值'), R[4][:40]
assert R[12].startswith('| 首页 | `index.html` | 80,600 | `' + OLDN + '` |'), R[12][:50]
assert R[19].startswith('| Map | `map.html` | 172,236 | `' + OLDN + '` |'), R[19][:50]
assert R[20].startswith('| Now | `now.html` | 21,733 | `' + OLDN + '` |'), R[20][:50]
assert R[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 198,549 字节 | 一轮一行，表体止于第 404 行 |', R[50]
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 214,047 字节，表行二百五十六条'), R[51][:60]
assert R[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 404 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |', R[52]
assert '（153,925 字节）' in R[54] and '（83,718 字节）' in R[54]
assert R[518].startswith('Round 409 索引与站点各一笔'), R[518][:30]
assert R[519] == '' and R[520] == ''

R[4] = R[4].replace('（Round 409）', '（Round 411）')
R[12] = R[12].replace('| 80,600 |', '| 81,272 |').replace('`' + OLDN + '`', '`' + GONE + '`')
R[19] = R[19].replace('| 172,236 |', '| 173,575 |').replace('`' + OLDN + '`', '`' + GONE + '`')
R[20] = R[20].replace('| 21,733 |', '| 21,756 |').replace('`' + OLDN + '`', '`' + GONE + '`')
R[50] = R[50].replace('198,549 字节', '199,573 字节').replace('表体止于第 404 行', '表体止于第 406 行')
R[51] = (R[51].replace('214,047 字节', '215,934 字节')
         .replace('表行二百五十六条', '表行二百五十八条')
         .replace('数据 153–405', '数据 153–407'))
R[52] = R[52].replace('表体止于第 404 行', '表体止于第 406 行')
R[54] = R[54].replace('（153,925 字节）', '（%s 字节）' % format(PC_NEW, ',')).replace(
    '（83,718 字节）', '（%s 字节）' % format(INV_NEW, ','))

RM_TAIL = (
    'Round 411 索引与站点各一笔（索引 `484a76e`、站点 `03420be`）：'
    '补记页 214,047 → 215,934、主索引 198,549 → 199,573，'
    '表体止于第 407 行、表行二百五十八条，份数句到三百七十二份；'
    '站点三页到 173,575 / 21,756 / 81,272（`now.html` 净涨 23：四张卡 434 与 516 比被挤掉的 435 与 495 多 20 字节，'
    '台账句三处换字另加 3 字节），十六页 514,537（第一次过 514,000）；'
    '这一笔同时将五份描述型台账推到 R411 截面，'
    '其中核对单到 156,156、短链总账到 84,410，另三份随本页同笔换值。'
)
R = R[:519] + ['', RM_TAIL] + R[519:]
rm_new = '\n'.join(R)

N = na.split('\n')
assert len(N) == 267, len(N)
assert N[10] == '| `index.html` | 80,600 | 16 | — |', N[10]
assert N[17].startswith('| `map.html` | 172,236 | 12 | —'), N[17][:40]
assert N[17].endswith('，R409 补第 403 行（记 R407）与第 404 行（记 R408）） |'), N[17][-60:]
assert N[20] == '| `now.html` | 21,733 | 11 | — （首页写作 `./`） |', N[20]
assert N[55].endswith('R409 复算 512,503（三页净涨 1,938：`map.html` 1,318、`now.html` 0、`index.html` 620）。'), N[55][-120:]
assert N[264].startswith('Round 409 索引与站点两笔'), N[264][:30]
assert N[265] == '' and N[266] == ''

N[10] = '| `index.html` | 81,272 | 16 | — |'
N[17] = N[17].replace('| 172,236 |', '| 173,575 |')
N[17] = N[17].replace(
    '，R409 补第 403 行（记 R407）与第 404 行（记 R408）） |',
    '，R409 补第 403 行（记 R407）与第 404 行（记 R408），R411 补第 405 行（记 R409）与第 406 行（记 R410）） |')
N[20] = '| `now.html` | 21,756 | 11 | — （首页写作 `./`） |'
N[55] = N[55] + ('R411 复算 514,537（三页净涨 2,034：`map.html` 1,339、`now.html` 23、`index.html` 672）。')

NA_TAIL = (
    'Round 411 索引与站点两笔（索引 `484a76e`、站点 `03420be`）：'
    '`map.html` 接上第 405、406 两行（616 与 653 字节）到 173,575，'
    '表后那句的首句也从「表已排到第 404 行」修到「第 406 行」、链尾续 68 字节，`</table>` 随两行下移到第 584 行；'
    '`now.html` 四张卡换到 410–407，新两张 434 与 516 比被挤掉的两张（930）多 20 字节，'
    '台账句三处换字另加 3 字节（中文数字换位序那两处等长），整页净涨 23 到 21,756；'
    '`index.html` 的 `Latest` 段续 672 字节到 81,272；十六页 514,537（三页 276,603）。'
)
N = N[:265] + ['', NA_TAIL] + N[265:]
na_new = '\n'.join(N)

S = su.split('\n')
assert len(S) == 111, len(S)
assert S[82] == '| R409 | `03bd91e` | 80,600 | 172,236 | 21,733 | 512,503 | 512,503 | 0 |', S[82]
assert S[83] == ''
ROW = '| R411 | `03420be` | 81,272 | 173,575 | 21,756 | 514,537 | 514,537 | 0 |'
S = S[:83] + [ROW] + S[83:]
su_new = '\n'.join(S)

for name, old, new in (('rm', rm, rm_new), ('na', na, na_new), ('su', su, su_new)):
    print('%s %d -> %d %+d' % (name, len(old.encode()), len(new.encode()), len(new.encode()) - len(old.encode())))
print('row %d bytes' % len(ROW.encode()))
if DRY:
    print('sha1 rm', hashlib.sha1(rm_new.encode()).hexdigest()[:10])
    print('sha1 na', hashlib.sha1(na_new.encode()).hexdigest()[:10])
    print('sha1 su', hashlib.sha1(su_new.encode()).hexdigest()[:10])
    sys.exit(0)

assert len(rm_new.encode()) == EXPECT_RM, len(rm_new.encode())
assert len(na_new.encode()) == EXPECT_NA, len(na_new.encode())
assert len(su_new.encode()) == EXPECT_SU, len(su_new.encode())
open(RM, 'w', encoding='utf-8').write(rm_new)
open(NA, 'w', encoding='utf-8').write(na_new)
open(SU, 'w', encoding='utf-8').write(su_new)
print('written')
