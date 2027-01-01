import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW_TAIL = (
    '| 358 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、'
    '`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、'
    '`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-358.md`、'
    '`docs/rounds/sums-audit.md` | 索引两页接上第 357 行（补记页表行二百零八 → 二百零九条、'
    '主索引份数句到「Round 36 到 Round 357，共三百二十二份」）；站点三页一笔：map 补第 357 行、'
    '到 143,163，两段表后句一起推至 357 与 356，now 四卡换 357–354、台账句到 `round-357.md` / '
    '三百二十二份 / 二百零八条 / 十六万七千二百四十三字节 / 第 357 行、到 21,862，首页 `Latest` '
    '补 R357 一段、到 64,365；四份描述型台账按现量口径收口到 467,324；末者建档 4,709，'
    '另在对账页表末补 R358 一行。这一轮两处新坑：索引载荷推送后与本机 `cmp` 差两行，'
    '落库版漏抄一个 print 循环、行为等价，用落库版本跑 `DRY=1` 复核通过；台账 B 载荷里同一段'
    '既 `insert` 又拼切片，插了两遍、行数 219 而非 218。 |'
)

ROW_IDX = (
    '| 358 | 2027-01-01 | [round-358.md](round-358.md) | 索引两页接上第 357 行：'
    '补记页 166,188 → 167,243、主索引 172,602 → 173,688、份数句到三百二十二份 | '
    '站点三页一笔：map 142,092 → 143,163、now 21,932 → 21,862、index 63,672 → 64,365；'
    '四份台账 105,657 / 66,436 / 108,983 / 62,999；十六页合计 467,324（现量口径） | '
    '`3c9e738` `b4ebd37` `32ce74a` `f08993c` `3406a78` `3f65de3` |'
)

PROSE = (
    ' Round 358 六笔数据、两仓：索引两页接上第 357 行、到 167,243 与 173,688（`3c9e738`），'
    '份数句到三百二十二份；站点三页一笔到 143,163 / 21,862 / 64,365（`b4ebd37`），map 补第 357 行、'
    '两段表后句一起推至 357 与 356，now 四卡换 357–354；四份描述型台账按现量口径分两支收口到 '
    '467,324（`32ce74a` / `f08993c`），建档 4,709（`3406a78`），另在对账页表末补 R358 一行'
    '（`3f65de3`）。另记：这一轮三处断言都按现量回调——`905f6b6` 真值二、`三百二十份` 真值三、'
    '`index.html` 里 `round-357` 真值一；`publish-checks.md` 里 `465,630` 原只一枚、`229,390` '
    '一枚，`site-nav-audit.md` 里 `467,324` 一枚而 `465,630` 住两枚；索引载荷推送后与本机 `cmp` '
    '差两行，落库版漏抄一个 print 循环、行为等价，用落库版本重跑 `DRY=1` 复核即可。'
)

s = TAIL.read_text()
b0 = len(s.encode())
assert b0 == 167243, b0
L = s.split('\n')
assert len(L) == 246 and L[217] == '' and L[216].startswith('| 357 |')
L = L[:217] + [ROW_TAIL] + L[217:]
out_tail = '\n'.join(L)
print('index-tail', b0, '->', len(out_tail.encode()))

s2 = IDX.read_text()
c0 = len(s2.encode())
assert c0 == 173688, c0
M = s2.split('\n')
assert len(M) == 467 and M[344] == '' and M[343].startswith('| 357 |')
assert M[18].count('三百二十二份') == 1
M[18] = M[18].replace('共三百二十二份', '共三百二十三份') + PROSE
M = M[:344] + [ROW_IDX] + M[344:]
out_idx = '\n'.join(M)
print('README', c0, '->', len(out_idx.encode()))
assert out_idx.count('三百二十三份') == 1 and out_idx.count('| 358 |') == 1

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out_tail)
IDX.write_text(out_idx)
