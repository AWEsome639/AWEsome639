import hashlib
import os
import sys

RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'
SU = 'docs/rounds/sums-audit.md'
DRY = os.environ.get('DRY') == '1'
EXPECT_RM = 125490
EXPECT_NA = 83188
EXPECT_SU = 7840
GONE = '03bd91e'
OLDN = 'af87d57'

rm = open(RM, encoding='utf-8').read()
na = open(NA, encoding='utf-8').read()
su = open(SU, encoding='utf-8').read()
assert len(rm.encode()) == 124919, len(rm.encode())
assert len(na.encode()) == 82415, len(na.encode())
assert len(su.encode()) == 7767, len(su.encode())

R = rm.split('\n')
assert len(R) == 519, len(R)
assert R[4].startswith('表里的字节数是 2027-01-02 当轮（Round 407）的 `wc -c` 实测值'), R[4][:40]
assert R[12].startswith('| 首页 | `index.html` | 79,980 | `' + OLDN + '` |'), R[12][:50]
assert R[19].startswith('| Map | `map.html` | 170,918 | `' + OLDN + '` |'), R[19][:50]
assert R[20].startswith('| Now | `now.html` | 21,733 | `' + OLDN + '` |'), R[20][:50]
assert R[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 197,551 字节 | 一轮一行，表体止于第 402 行 |', R[50]
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 212,183 字节，表行二百五十四条'), R[51][:60]
assert R[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 402 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |', R[52]
assert '（151,753 字节）' in R[54] and '（82,968 字节）' in R[54]
assert R[516].startswith('Round 407 索引与站点各一笔'), R[516][:30]
assert R[517] == '' and R[518] == ''

R[4] = R[4].replace('（Round 407）', '（Round 409）')
R[12] = R[12].replace('| 79,980 |', '| 80,600 |').replace('`' + OLDN + '`', '`' + GONE + '`')
R[19] = R[19].replace('| 170,918 |', '| 172,236 |').replace('`' + OLDN + '`', '`' + GONE + '`')
R[20] = R[20].replace('`' + OLDN + '`', '`' + GONE + '`')
R[50] = R[50].replace('197,551 字节', '198,549 字节').replace('表体止于第 402 行', '表体止于第 404 行')
R[51] = (R[51].replace('212,183 字节', '214,047 字节')
         .replace('表行二百五十四条', '表行二百五十六条')
         .replace('数据 153–403', '数据 153–405'))
R[52] = R[52].replace('表体止于第 402 行', '表体止于第 404 行')
R[54] = R[54].replace('（151,753 字节）', '（153,925 字节）').replace('（82,968 字节）', '（83,718 字节）')

RM_TAIL = (
    'Round 409 索引与站点各一笔（索引 `11c6025`、站点 `03bd91e`）：'
    '补记页 212,183 → 214,047、主索引 197,551 → 198,549，'
    '表体止于第 405 行、表行二百五十六条，份数句到三百七十份；'
    '站点三页到 172,236 / 21,733 / 80,600（`now.html` 整页净零：四卡与被挤掉的逐位等长，台账句两处换字一多一少相抵），'
    '十六页 512,503（第一次过 512,000）；这一笔同时将五份描述型台账推到 R409 截面，'
    '其中核对单到 153,925、短链总账到 83,718，另三份随本页同笔换值。'
)
R = R[:517] + ['', RM_TAIL] + R[517:]
rm_new = '\n'.join(R)

N = na.split('\n')
assert len(N) == 265, len(N)
assert N[10] == '| `index.html` | 79,980 | 16 | — |', N[10]
assert N[17].startswith('| `map.html` | 170,918 | 12 | —'), N[17][:40]
assert N[17].endswith('，R407 补第 401 行（记 R405）与第 402 行（记 R406）） |'), N[17][-60:]
assert N[20] == '| `now.html` | 21,733 | 11 | — （首页写作 `./`） |', N[20]
assert N[55].endswith('R407 复算 510,565（三页净涨 1,930：`map.html` 1,319、`now.html` −10、`index.html` 621）。'), N[55][-120:]
assert N[262].startswith('Round 407 索引与站点两笔'), N[262][:30]
assert N[263] == '' and N[264] == ''

N[10] = '| `index.html` | 80,600 | 16 | — |'
N[17] = N[17].replace('| 170,918 |', '| 172,236 |')
N[17] = N[17].replace(
    '，R407 补第 401 行（记 R405）与第 402 行（记 R406）） |',
    '，R407 补第 401 行（记 R405）与第 402 行（记 R406），R409 补第 403 行（记 R407）与第 404 行（记 R408）） |')
N[55] = N[55] + ('R409 复算 512,503（三页净涨 1,938：`map.html` 1,318、`now.html` 0、`index.html` 620）。')

NA_TAIL = (
    'Round 409 索引与站点两笔（索引 `11c6025`、站点 `03bd91e`）：'
    '`map.html` 接上第 403、404 两行（595 与 653 字节）到 172,236，'
    '表后那句的首句也从「表已排到第 402 行」修到「第 404 行」、链尾续 68 字节，`</table>` 随两行下移到第 582 行；'
    '`now.html` 四张卡换到 408–405，新两张 434 与 495 与被挤掉的两张 434 与 495 逐位等长，'
    '台账句五处替换里两处换字一多一少相抵、仍是 409 字节，整页净零仍在 21,733；'
    '`index.html` 的 `Latest` 段续 620 字节到 80,600；十六页 512,503（三页 274,569）。'
)
N = N[:263] + ['', NA_TAIL] + N[263:]
na_new = '\n'.join(N)

S = su.split('\n')
assert len(S) == 110, len(S)
assert S[81] == '| R407 | `af87d57` | 79,980 | 170,918 | 21,733 | 510,565 | 510,565 | 0 |', S[81]
assert S[82] == ''
ROW = '| R409 | `03bd91e` | 80,600 | 172,236 | 21,733 | 512,503 | 512,503 | 0 |'
assert len(ROW.encode()) == 72, len(ROW.encode())
S = S[:82] + [ROW] + S[82:]
su_new = '\n'.join(S)

for name, old, new in (('rm', rm, rm_new), ('na', na, na_new), ('su', su, su_new)):
    print('%s %d -> %d %+d' % (name, len(old.encode()), len(new.encode()), len(new.encode()) - len(old.encode())))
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
