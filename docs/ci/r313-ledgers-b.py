import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

P1 = '四份描述型台账这一轮收口到 391,789：核对单 47,286 → 48,248、短链总账 37,903 → 38,468（`cf5a81a`）、本页与导航审计随之换数。'

P2 = '索引两页也在这一轮接上第 312 行：补记页 106,836 → 108,213、主索引 118,797 → 119,740（`a32ed5f`）。两条新行写的都是 R312 那一轮的账：五笔数据、两仓、四张台账加一份建档，十六页合计停在 390,532。'

NA_BULLET = '- R313（2027-01-01）：`map.html` 轮次表接上第 312 行、到 95,461（长 913 字节）；`now.html` 四张卡 308–311 换到 309–312、到 21,895（长 6 字节——新卡 512、挤掉的 308 那行 506，相减正好 6，台账句里替换都等长），`index.html` 的 `Latest` 补 R312 一段、到 36,499（长 338）；三页同笔 `ac28c94`。台账句同时换到 `round-312.md` / 二百七十七份 / 一百六十三条 / 108,213 字节、第 312 行。这一轮插卡时头一版误用赋值，将要留的那张换掉了，改成 `insert` 才稳。'

R = RM.read_text(encoding='utf-8')
assert R.count('当轮（Round 312）') == 1
R = R.replace('当轮（Round 312）', '当轮（Round 313）')
for old, new in (('| 首页 | `index.html` | 36,161 | `7368bac` |', '| 首页 | `index.html` | 36,499 | `ac28c94` |'),
                 ('| Map | `map.html` | 94,548 | `7368bac` |', '| Map | `map.html` | 95,461 | `ac28c94` |'),
                 ('| Now | `now.html` | 21,889 | `7368bac` |', '| Now | `now.html` | 21,895 | `ac28c94` |')):
    assert R.count(old) == 1, (old, R.count(old))
    R = R.replace(old, new)
for old, new in (('| 主索引 | 同仓 `docs/rounds/README.md` | 118,797 字节 | 一轮一行，表体止于第 311 行 |', '| 主索引 | 同仓 `docs/rounds/README.md` | 119,740 字节 | 一轮一行，表体止于第 312 行 |'),
                 ('106,836 字节，表行一百六十二条（含表头两行，数据 153–311', '108,213 字节，表行一百六十三条（含表头两行，数据 153–312'),
                 ('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 311 行 |', '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 312 行 |')):
    assert R.count(old) == 1, (old, R.count(old))
    R = R.replace(old, new)
assert R.endswith('\n')
R = R.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'

N = NA.read_text(encoding='utf-8')
for old, new in (('| `index.html` | 36,161 | 16 |', '| `index.html` | 36,499 | 16 |'),
                 ('| `map.html` | 94,548 | 12 |', '| `map.html` | 95,461 | 12 |'),
                 ('| `now.html` | 21,889 | 11 |', '| `now.html` | 21,895 | 11 |')):
    assert N.count(old) == 1, (old, N.count(old))
    N = N.replace(old, new)
assert N.count('，R312 补第 311 行') == 1
N = N.replace('，R312 补第 311 行', '，R312 补第 311 行，R313 补第 312 行')
assert N.count('R312 复算 390,532。') == 1
N = N.replace('R312 复算 390,532。', 'R312 复算 390,532。R313 复算 391,789。')
assert N.endswith('\n')
N = N.rstrip('\n') + '\n' + NA_BULLET + '\n'

if os.environ.get('DRY'):
    print('dry', len(R.encode()), len(N.encode()))
    sys.exit(0)

RM.write_text(R, encoding='utf-8')
NA.write_text(N, encoding='utf-8')
print('ok', len(R.encode()), len(N.encode()))
