import hashlib, os, sys

TAIL = 'docs/rounds/index-tail.md'
IDX = 'docs/rounds/README.md'
DRY = os.environ.get('DRY') == '1'

A414 = ('| 414 | 站点 `map.html`、`now.html`、`index.html`、`ci/r417-site.py`、`.github/workflows/r417-site.yml`；'
        '主页 `docs/ci/r417-index.py`、`.github/workflows/r417-index.yml`、`docs/rounds/index-tail.md`、'
        '`docs/rounds/README.md`、`docs/rounds/round-417.md` | '
        '这一轮将 R415、R416 两轮欠下的索引与站点两笔补齐、末者建档：索引两页 219,875 / 201,755 → 221,873 / 202,866、'
        '份数句到三百七十八份；站点三页 176,498 / 21,849 / 82,701 → 178,090 / 21,936 / 83,455，'
        '`map.html` 补第 411、412 两行并续链尾、`now.html` 四卡换 416–413、台账句到 `round-416.md`，'
        '`index.html` 的 `Latest` 续 R415、R416 两段 | '
        '两支载荷 `b3fed2b`、`16097df` 各挂一支 runner，索引数据 `e5c0956`、站点数据 `01cf1ca`；'
        '建档 4,540（`eeb2c20`），`docs/rounds/` 到三百八十二份；十六页合计 518,982 → 521,415。 |')

A415 = ('| 415 | 主页 `docs/ci/r418-ledger-a.py`、`docs/ci/r418-ledger-b.py`、`.github/workflows/r418-ledgers.yml`、'
        '`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
        '`docs/rounds/sums-audit.md`、`docs/ci/r418-fix.py`、`.github/workflows/r418-fix.yml`、`docs/rounds/round-418.md` | '
        '这一轮将五份描述型台账对齐到 R417 截面，另补一支段序订正：核对单 160,728 → 163,053（新起 `### Round 417` 章）、'
        '短链总账 85,611 → 86,152、阅读地图 127,418 → 128,038、导航审计 85,839 → 86,710、对账页 8,132 → 8,205；'
        '`site-nav-audit.md` 里 R417 段反插到了 R415 之前，两段换位并归一中间空行后落定 86,709 | '
        '台账甲乙 `7207739` → `ca2ecd9`（五份合计 467,728 → 472,157）、订正 `b5b2c66` → `b0a7a63`，'
        '建档 4,943（`3c2d647`）；`docs/rounds/` 到三百八十三份；十六页合计仍 521,415。 |')

B414 = ('| 414 | 2027-01-02 | [round-417.md](round-417.md) | 将 R415、R416 两轮欠下的索引与站点两笔补齐：'
        '索引两页 219,875 / 201,755 → 221,873 / 202,866、份数句到三百七十八份；'
        '站点三页 176,498 / 21,849 / 82,701 → 178,090 / 21,936 / 83,455，'
        '`map.html` 补第 411、412 两行、`now.html` 四卡换 416–413、`index.html` 续 R415 与 R416 两段 | '
        '两支载荷加两支 runner，数据两笔落库（`e5c0956` / `01cf1ca`）；建档 4,540（`eeb2c20`）；'
        '十六页合计 518,982 → 521,415 |')

B415 = ('| 415 | 2027-01-02 | [round-418.md](round-418.md) | 将五份描述型台账对齐到 R417 截面，另补一支段序订正：'
        '核对单 160,728 → 163,053、短链总账 85,611 → 86,152、阅读地图 127,418 → 128,038、导航审计 85,839 → 86,710、'
        '对账页 8,132 → 8,205；`site-nav-audit.md` 两段换位置正（86,710 → 86,709） | '
        '三笔数据：台账甲乙（`7207739` → `ca2ecd9`，五份合计 467,728 → 472,157）、订正（`b5b2c66` → `b0a7a63`）、'
        '建档 4,943（`3c2d647`）；`docs/rounds/` 到三百八十三份；十六页仍 521,415 |')

def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()

def wr(p, s):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)

A = rd(TAIL).split('\n')
B = rd(IDX).split('\n')

assert len(A) == 302, len(A)
assert len(B) == 523, len(B)
assert A[272].startswith('| 413 |'), A[272][:20]
assert A[273] == '', repr(A[273])
assert B[399].startswith('| 413 |'), B[399][:20]
assert B[400] == '', repr(B[400])
assert '三百七十八份' in B[18], B[18][:80]
assert 'Round 36 到 Round 412' in B[18], B[18][:80]

A2 = A[:273] + [A414, A415] + A[273:]
B2 = list(B)
B2[18] = B2[18].replace('Round 36 到 Round 412，共三百七十八份',
                        'Round 36 到 Round 414，共三百八十份')
B2 = B2[:400] + [B414, B415] + B2[400:]

ta = '\n'.join(A2).encode()
tb = '\n'.join(B2).encode()
print('tail', len(ta), 'lines', len(A2), hashlib.sha1(ta).hexdigest()[:10])
print('readme', len(tb), 'lines', len(B2), hashlib.sha1(tb).hexdigest()[:10])

EXPECT_TAIL = 223703
EXPECT_IDX = 203968
if DRY:
    sys.exit(0)
assert len(ta) == EXPECT_TAIL, (len(ta), EXPECT_TAIL)
assert len(tb) == EXPECT_IDX, (len(tb), EXPECT_IDX)
wr(TAIL, '\n'.join(A2))
wr(IDX, '\n'.join(B2))
print('WROTE')
