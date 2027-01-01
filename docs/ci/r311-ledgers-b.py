import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
R = ROOT / 'docs' / 'reading-map.md'
A = ROOT / 'docs' / 'site-nav-audit.md'

P1 = (
    '回执与本地不等五字节，`diff` 下来是本机写 `.__len__()`、远端写 `len([...])`——'
    '两写法等价，差的不是编码事故。写法朴素一点，回执对不上时才只剩一件真事可查。'
)
P2 = (
    '四份描述型台账这一轮收口到 389,089：核对单 45,550 → 46,436、短链总账 36,923 → 37,425（`2b8c890`）、'
    '本页与导航审计随之换数。'
)

BUL = (
    '- R311（2027-01-01）：`map.html` 轮次表接上第 310 行、到 93,653（长 891 字节）；'
    '`now.html` 四张卡 306–309 换到 307–310、到 21,850（长 18 字节——新卡 485 字节、'
    '挤掉的 306 那行 473，台账句 400 → 406，两下一共长 18），'
    '台账句同时换到 `round-310.md` / 二百七十五份 / 一百六十一条 / 105,395 字节、第 310 行；'
    '`index.html` 的 `Latest` 补 R310 一段、到 35,652（长 560）；三页同笔 `b3d89c8`。'
    '本表十六行的字节跟着换，nav 条数一处未动。'
)

r = R.read_text(encoding='utf-8')
assert r.count('当轮（Round 310）的') == 1
r = r.replace('当轮（Round 310）的', '当轮（Round 311）的')

for old, new in [
    ('| 首页 | `index.html` | 35,092 | `d531880` |', '| 首页 | `index.html` | 35,652 | `b3d89c8` |'),
    ('| Map | `map.html` | 92,762 | `d531880` |', '| Map | `map.html` | 93,653 | `b3d89c8` |'),
    ('| Now | `now.html` | 21,832 | `d531880` |', '| Now | `now.html` | 21,850 | `b3d89c8` |'),
    ('116,716 字节 | 一轮一行，表体止于第 309 行', '117,816 字节 | 一轮一行，表体止于第 310 行'),
    ('104,052 字节，表行一百六十条（含表头两行，数据 153–309，',
     '105,395 字节，表行一百六十一条（含表头两行，数据 153–310，'),
    ('表体止于第 294 行', '表体止于第 310 行'),
]:
    assert r.count(old) == 1, old
    r = r.replace(old, new)

r2 = r.rstrip('\n') + '\n' + P1 + '\n\n' + P2 + '\n'

a = A.read_text(encoding='utf-8')
for old, new in [
    ('| `index.html` | 35,092 | 16 |', '| `index.html` | 35,652 | 16 |'),
    ('| `map.html` | 92,762 | 12 |', '| `map.html` | 93,653 | 12 |'),
    ('| `now.html` | 21,832 | 11 |', '| `now.html` | 21,850 | 11 |'),
    ('R310 补第 309 行） |', 'R310 补第 309 行，R311 补第 310 行） |'),
    ('R310 复算 387,620。', 'R310 复算 387,620。R311 复算 389,089。'),
]:
    assert a.count(old) == 1, old
    a = a.replace(old, new)

a2 = a.rstrip('\n') + '\n' + BUL + '\n'

print('map', len(r2.encode('utf-8')), 'audit', len(a2.encode('utf-8')))

if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

R.write_text(r2, encoding='utf-8')
A.write_text(a2, encoding='utf-8')
print('written')
