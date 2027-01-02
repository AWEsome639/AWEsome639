#!/usr/bin/env python3
# Round 430 ledger pass: five descriptive ledgers to the round 429 cross-section.
import sys
import hashlib

NL = chr(10)
from pathlib import Path

EXPECT = {'docs/publish-checks.md': 176555, 'docs/shortlink-inventory.md': 89213,
          'docs/reading-map.md': 131189, 'docs/site-nav-audit.md': 91549,
          'docs/rounds/sums-audit.md': 8570}
BEFORE_TOTAL = 497076
BEFORE_INDEX = '532,084'

ROOT = Path(__file__).resolve().parent
for _ in range(6):
    if (ROOT / 'docs' / 'publish-checks.md').exists():
        break
    ROOT = ROOT.parent
else:
    sys.exit('docs/ not found')

INV = '- Round 429 索引与站点两笔先后落地后合到 534,207（索引 `4d1cfe3`、站点 `3e1df9e`）：`map.html` 接上第 423、424 两行（671 与 652 字节）到 186,634，表后句句首推到「第 424 行」、又在链尾前补一句 68 字节；`now.html` 四张卡进 428 与 427 两张（478 与 510），退掉 426 与 425 两张（455 与 510，合计 965），卡片净增 23、台账句长三字节，整页净增 26 到 21,827；`index.html` 的 `Latest` 段续 R427 与 R428 两段共 704 字节到 87,812；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。'
RM = 'Round 429 索引与站点各一笔（索引 `4d1cfe3`、站点 `3e1df9e`）：补记页 230,380 → 232,091、主索引 208,518 → 209,691，表体止于第 425 行、表行二百七十六条，份数句到三百九十份；站点三页到 186,634 / 21,827 / 87,812，`map.html` 表后句推到「第 424 行」并补一句 68 字节，`now.html` 四卡换 428–425；十六页 534,207（三页 296,273）。这一笔同时将五份描述型台账推到 R429 截面，其中核对单到 {PCB}、短链总账到 {INVB}，另三份随本页同笔换值。'
NA = 'Round 429 索引与站点两笔（索引 `4d1cfe3`、站点 `3e1df9e`）：`map.html` 接上第 423、424 两行（671 与 652 字节）到 186,634，`</table>` 随两行下移到第 603 行，表后句句首推到「第 424 行」，又在链尾前补一句 68 字节；`now.html` 四张卡进 428 与 427 两张（478 与 510），退掉 426 与 425 两张（455 与 510，合计 965），卡片净增 23、台账句长三字节，整页净增 26 到 21,827；`index.html` 的 `Latest` 段续 R427 与 R428 两段共 704 字节到 87,812。这一笔仍是「先改句子、再插行」：先改表后句（改前在 1-based 602）的句首与链尾，再从末个 `</table>`（当时 1-based 601）之前插两行，插完表后句落到 604，末了回查新数字与 `count(表已排到第) == 1`；`now.html` 四卡切片只删 108 与 109 两张、留 106 与 107 在原位，收尾 `</ul>` 仍落在第 110 行。'
P1 = '索引两页 `4d1cfe3`（载荷 `f131ac3`：`docs/ci/r429-index.py` 与 runner `.github/workflows/r429-index.yml` 同笔，`paths` 指 runner 自身路径）：`index-tail.md` 230,380 → 232,091（+1,711，312 → 314 行，接第 424、425 两行各 890 与 819 字节，表行二百七十四 → 二百七十六条、数据 153–425）；`rounds/README.md` 208,518 → 209,691（+1,173，533 → 535 行，两行各 624 与 550 字节，份数句换到「到 Round 424，共三百九十份」，少一字、缩 3 字节）。'
P2 = '站点三页 `3e1df9e`（载荷 `a13277f`，runner `.github/workflows/r429-site.yml` 与载荷同笔）：`map.html` 185,241 → 186,634（第 423、424 两行 671 与 652 字节，`</table>` 随两行下移到第 603 行，表后句句首推到「第 424 行」、链尾前再补一句 68 字节）；`now.html` 21,801 → 21,827（四张卡进 428 与 427 两张 478 与 510，退掉 426 与 425 两张 455 与 510，卡片净增 23、台账句长三字节，整页净增 26）；`index.html` 87,108 → 87,812（`Latest` 续 R427 与 R428 两段共 704 字节，末行两处 `round-427` 与一处「第 427 轮」等长换到 428，字节不动）。'
P3 = '另记三处：这一笔补的是 R427、R428 两轮各自欠下的索引与站点各一笔——索引与站点同时落后两轮，所以章头一次跨两轮；两个表的行号口径差一行（索引行按「轮次 − 3」、`map.html` 表行按「轮次 − 4」），同一轮在两张表里落点不同，断言行首要用整串、别按下标反推；`map.html` 的两句话（句首与链尾）都写着「第 422 行」，必须先将句子改净再插行，否则句子挪到第 604 行、按旧行号会改到新表行上；`now.html` 四卡切片只删 108 与 109 两张、留 106 与 107 在原位，收尾 `</ul>` 仍落在第 110 行。'
P4 = '结构数照旧现量：`map.html` 的 `<tr><td>` 434 → 436，`<table` 与 `</table>` 各 4，「表已排到第」仍只一处、落点从第 602 行到第 604 行，末个 `</table>` 从第 601 行到第 603 行；这一轮四张表的数据行全在行首、没有一行缩进，所以「全文出现次数」与「行首出现次数」两把尺同值 436，两把都要核、只核一把会漏掉将来某一行缩进走样。`now.html` 卡片仍四张，序为 428–425；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。另有两处口径写准：`now.html` 净增 26 是两笔相加——换卡 +23（进 478 与 510、退 455 与 510），台账句 +3（索引字节从「二十三万零三百八十」换成「二十三万二千零九十一」，多一字、长 3 字节；档案名、份数、表行、行号另四处等长换），只看 26 会误判成「只换了两张卡」；`map.html` 净增 1,393 与上一笔的 1,393 又撞上（671 + 652 + 换行 2 + 链句 68），增量相同不代表没跑，判落地只认 `git log` 的数据提交、`ls-tree` 的字节与内容 sha1 三样。'
P5 = '十六页合计按现量相加：532,084 → 534,207（三页 294,150 → 296,273，增 2,123：`map.html` 1,393、`now.html` 26、`index.html` 704；其余十三页一字未动）。五份描述型台账随本笔一起到 {TOTAL} 字节（核对单 {PCB}、短链总账 {INVB}、阅读地图 {RMB}、导航审计 {NAB}、对账页 {SUB}），比上一笔的 497,076 长出 {DELTA} 字节；这一笔仍是先落短链、再排其余，两轮之间的账才对得上。'


def load(rel):
    return (ROOT / rel).read_text(encoding='utf-8').split(NL)


def dump(rel, lines):
    return NL.join(lines).encode('utf-8')


def sha(b):
    return hashlib.sha1(b).hexdigest()


def check(rel, lines):
    b = dump(rel, lines)
    print(f'{rel:34s} -> {len(b):>7d} ({len(b)-EXPECT[rel]:+5d})  elems {len(lines):>4d}  sha1 {sha(b)[:10]}')
    return b, len(b)


# ---------- shortlink-inventory.md ----------
I = load('docs/shortlink-inventory.md')
assert len(NL.join(I).encode()) == EXPECT['docs/shortlink-inventory.md']
assert I[2].startswith('时点：Round 427（2027-01-02）。') and '页面合计 532,084 字节' in I[2]
assert I[10].startswith('| `map.html` | 185,241 | 24 | 22 |')
assert I[13].startswith('| `now.html` | 21,801 | 26 | 24 |')
assert I[15].startswith('| `index.html` | 87,108 | 19 | 18 |')
assert I[306].startswith('- Round 427 索引与站点两笔先后落地后合到 532,084')
assert I[307] == '' and I[308] == ''
I[2] = I[2].replace('时点：Round 427', '时点：Round 429', 1).replace('页面合计 532,084 字节', '页面合计 534,207 字节', 1)
assert '时点：Round 429' in I[2] and '页面合计 534,207 字节' in I[2]
I[10] = I[10].replace('185,241', '186,634', 1)
I[13] = I[13].replace('21,801', '21,827', 1)
I[15] = I[15].replace('87,108', '87,812', 1)
assert '186,634' in I[10] and '21,827' in I[13] and '87,812' in I[15]
I2 = I[:307] + [INV, ''] + I[307:]
INV_OUT, INV_BYTES = check('docs/shortlink-inventory.md', I2)

# ---------- reading-map.md ----------
PCB0 = '999,999'
R = load('docs/reading-map.md')
assert len(NL.join(R).encode()) == EXPECT['docs/reading-map.md']
assert '（Round 427）' in R[4]
assert R[12].startswith('| 首页 | `index.html` | 87,108 | `7cb8e92` |')
assert R[19].startswith('| Map | `map.html` | 185,241 | `7cb8e92` |')
assert R[20].startswith('| Now | `now.html` | 21,801 | `7cb8e92` |')
assert R[50].startswith('| 主索引 | 同仓 `docs/rounds/README.md` | 208,518 字节 | 一轮一行，表体止于第 423 行 |')
assert R[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 230,380 字节，表行二百七十四条（含表头两行，数据 153–423')
assert R[52].startswith('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 422 行 |')
assert '`docs/publish-checks.md`（176,555 字节）' in R[54] and '`docs/shortlink-inventory.md`（89,213 字节）' in R[54]
assert R[536].startswith('Round 427 索引与站点各一笔') and R[537] == ''
R[4] = R[4].replace('（Round 427）', '（Round 429）', 1)
R[12] = R[12].replace('87,108', '87,812', 1).replace('`7cb8e92`', '`3e1df9e`', 1)
R[19] = R[19].replace('185,241', '186,634', 1).replace('`7cb8e92`', '`3e1df9e`', 1)
R[20] = R[20].replace('21,801', '21,827', 1).replace('`7cb8e92`', '`3e1df9e`', 1)
R[50] = R[50].replace('208,518 字节', '209,691 字节', 1).replace('第 423 行', '第 425 行', 1)
R[51] = R[51].replace('230,380 字节', '232,091 字节', 1).replace('表行二百七十四条', '表行二百七十六条', 1).replace('数据 153–423', '数据 153–425', 1)
R[52] = R[52].replace('第 422 行', '第 424 行', 1)
R[54] = R[54].replace('（176,555 字节）', f'（{PCB0} 字节）', 1).replace('（89,213 字节）', f'（{INV_BYTES:,} 字节）', 1)
assert '`3e1df9e`' in R[12] and '第 425 行' in R[50] and '第 424 行' in R[52] and '二百七十六条' in R[51]
RM_PROSE = RM.format(PCB=PCB0, INVB=f'{INV_BYTES:,}')
R2 = R[:537] + [RM_PROSE, ''] + R[537:]
RM_OUT, RM_BYTES = check('docs/reading-map.md', R2)

# ---------- site-nav-audit.md ----------
N = load('docs/site-nav-audit.md')
assert len(NL.join(N).encode()) == EXPECT['docs/site-nav-audit.md']
assert N[55].endswith('R427 复算 532,084（三页净涨 2,123：`map.html` 1,385、`now.html` 10、`index.html` 728）。')
assert N[282].startswith('Round 427 索引与站点两笔') and N[283] == ''
N[55] = N[55] + 'R429 复算 534,207（三页净涨 2,123：`map.html` 1,393、`now.html` 26、`index.html` 704）。'
N2 = N[:283] + [NA, ''] + N[283:]
NA_OUT, NA_BYTES = check('docs/site-nav-audit.md', N2)

# ---------- sums-audit.md ----------
S = load('docs/rounds/sums-audit.md')
assert len(NL.join(S).encode()) == EXPECT['docs/rounds/sums-audit.md']
assert S[91].startswith('| R425 | `ad8de22` | 86,380 | 183,856 | 21,791 | 529,961 | 529,961 | 0 |')
assert S[92].startswith('| R427 | `7cb8e92` | 87,108 | 185,241 | 21,801 | 532,084 | 532,084 | 0 |')
assert S[93] == ''
SU_ROW = '| R429 | `3e1df9e` | 87,812 | 186,634 | 21,827 | 534,207 | 534,207 | 0 |'
S2 = S[:93] + [SU_ROW] + S[93:]
SU_OUT, SU_BYTES = check('docs/rounds/sums-audit.md', S2)

# ---------- publish-checks.md ----------
P = load('docs/publish-checks.md')
assert len(NL.join(P).encode()) == EXPECT['docs/publish-checks.md']
assert P[948] == '### Round 427'
assert P[958].startswith('十六页合计按现量相加：529,961 → 532,084')
assert P[959] == '' and P[960] == '' and P[961] == ''
BASE = P[:960]
TAIL = P[960:]
delta_w = 4
for _ in range(4):
    body = ['### Round 429', '', P1, '', P2, '', P3, '', P4, '',
            P5.format(TOTAL='000,000', PCB=PCB0, INVB=f'{INV_BYTES:,}', RMB=f'{RM_BYTES:,}', NAB=f'{NA_BYTES:,}', SUB=f'{SU_BYTES:,}', DELTA='Z' * delta_w), '']
    P2L = BASE + body + TAIL
    PC_BYTES = len(dump('docs/publish-checks.md', P2L))
    TOT = PC_BYTES + INV_BYTES + RM_BYTES + NA_BYTES + SU_BYTES
    delta = TOT - BEFORE_TOTAL
    if len(f'{TOT:,}') == 7 and len(f'{delta:,}') == delta_w:
        break
    delta_w = len(f'{delta:,}')
else:
    sys.exit('total never settled')
assert len(f'{PC_BYTES:,}') == 7
TXT = NL.join(P2L).replace('000,000', f'{TOT:,}', 1).replace(PCB0, f'{PC_BYTES:,}').replace('Z' * delta_w, f'{delta:,}', 1)
assert '000,000' not in TXT and PCB0 not in TXT and 'Z' * delta_w not in TXT
P3L = TXT.split(NL)
PC_OUT, _ = check('docs/publish-checks.md', P3L)
assert len(PC_OUT) == PC_BYTES
TXT_R = NL.join(R2).replace(PCB0, f'{PC_BYTES:,}')
assert len(TXT_R.encode()) == RM_BYTES, (len(TXT_R.encode()), RM_BYTES)
R3L = TXT_R.split(NL)

TOTAL_OUT = PC_BYTES + INV_BYTES + RM_BYTES + NA_BYTES + SU_BYTES
print('five ledgers' + ' ' * 21 + f'{BEFORE_TOTAL:>7d} -> {TOTAL_OUT:>7d} ({TOTAL_OUT-BEFORE_TOTAL:+5d})')
assert P3L.count('### Round 429') == 1
assert sum(1 for x in P3L if x.startswith('### Round')) == 47
assert P3L[948] == '### Round 427' and P3L[959] == '' and P3L[960] == '### Round 429' and P3L[971] == ''
assert P3L[970].startswith('十六页合计按现量相加：532,084 → 534,207')

EXPECT_SHA = {'docs/publish-checks.md': 'f80c5e95fce047ee5ef8c3db2b674b51f8e41f2c',
             'docs/shortlink-inventory.md': 'a8500978cb8ff60e46d93dcce3ffef9c44c7dfa4',
             'docs/reading-map.md': '0a43be22844e69bf3b32867fe6c297f4b0785f9d',
             'docs/site-nav-audit.md': '9719c81a810c118a055b0d3f53e2ca009972b61a',
             'docs/rounds/sums-audit.md': '50cd14108e49918e030c67b014f28571eae491ca'}
OUT = {'docs/publish-checks.md': P3L, 'docs/shortlink-inventory.md': I2, 'docs/reading-map.md': R3L,
       'docs/site-nav-audit.md': N2, 'docs/rounds/sums-audit.md': S2}
for rel, lines in OUT.items():
    got = sha(dump(rel, lines))
    if got != EXPECT_SHA[rel]:
        sys.exit(f'sha1 mismatch on {rel}: {got} != {EXPECT_SHA[rel]}')

if __import__('os').environ.get('DRY') == '1':
    print('DRY run, nothing written')
    sys.exit(0)

(ROOT / 'docs/publish-checks.md').write_text(NL.join(P3L), encoding='utf-8')
(ROOT / 'docs/shortlink-inventory.md').write_text(NL.join(I2), encoding='utf-8')
(ROOT / 'docs/reading-map.md').write_text(NL.join(R3L), encoding='utf-8')
(ROOT / 'docs/site-nav-audit.md').write_text(NL.join(N2), encoding='utf-8')
(ROOT / 'docs/rounds/sums-audit.md').write_text(NL.join(S2), encoding='utf-8')
print('written')
