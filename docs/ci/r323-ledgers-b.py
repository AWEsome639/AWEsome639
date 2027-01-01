import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
if os.environ.get('DRY'):
    print('dry ok')
    sys.exit(0)

RM = ROOT / 'docs/reading-map.md'
SNA = ROOT / 'docs/site-nav-audit.md'
SHA_A = '55da730'

r = RM.read_text(encoding='utf-8')
assert r.count('当轮（Round 322）') == 1
r = r.replace('当轮（Round 322）', '当轮（Round 323）', 1)

for old, new in (
    ('| 首页 | `index.html` | 40,963 | `a6b5bad` |', '| 首页 | `index.html` | 41,636 | `984a260` |'),
    ('| Map | `map.html` | 105,579 | `a6b5bad` |', '| Map | `map.html` | 106,476 | `984a260` |'),
    ('| Now | `now.html` | 21,785 | `a6b5bad` |', '| Now | `now.html` | 21,801 | `984a260` |'),
    ('130,517 字节 | 一轮一行，表体止于第 321 行 |', '131,949 字节 | 一轮一行，表体止于第 322 行 |'),
    ('121,402 字节，表行一百七十二条（含表头两行，数据 153–321，',
     '122,777 字节，表行一百七十三条（含表头两行，数据 153–322，'),
    ('| 表体止于第 321 行 |', '| 表体止于第 322 行 |'),
    ('`docs/publish-checks.md`（56,848 字节）', '`docs/publish-checks.md`（57,823 字节）'),
    ('`docs/shortlink-inventory.md`（45,068 字节）', '`docs/shortlink-inventory.md`（45,886 字节）'),
):
    assert r.count(old) == 1, old
    r = r.replace(old, new, 1)

P1 = (
    'Round 323 这一轮收口到 407,913：核对单 56,848 → 57,823、短链总账 45,068 → 45,886（`' + SHA_A + '`）、'
    '本页与导航审计随之换数。这一轮将 `map.html` 那两段「表已排到第 N 行」推到 322 与 321，'
    '仍是两段、仍差一轮；收口要整段重写成一段，不是每轮各续一句。'
)
P2 = (
    '索引两页也在这一轮接上第 322 行：补记页 121,402 → 122,777、主索引 130,517 → 131,949（`1c54109`）；'
    '站点三页 105,579 → 106,476 / 21,785 → 21,801 / 40,963 → 41,636（`984a260`），十六页合计到 407,913。'
    '两条新行写的都是 R322 那一轮的账：六笔数据（其中两笔是同一路径的 `ci:` 重推）、两仓、'
    '四份台账加一份建档。'
)
assert r.rstrip('\n').endswith('六笔数据、两仓、四份台账加一份建档。')
r = r.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'
assert r.count('Round 323 这一轮收口到 407,913') == 1
RM.write_text(r, encoding='utf-8')

s = SNA.read_text(encoding='utf-8')
assert s.count('| `index.html` | 40,963 | 16 | — |') == 1
s = s.replace('| `index.html` | 40,963 | 16 | — |', '| `index.html` | 41,636 | 16 | — |', 1)
assert s.count('| `map.html` | 105,579 | 12 | — （') == 1
s = s.replace('| `map.html` | 105,579 | 12 | — （', '| `map.html` | 106,476 | 12 | — （', 1)
assert s.count('R322 补第 321 行） |') == 1
s = s.replace('R322 补第 321 行） |', 'R322 补第 321 行，R323 补第 322 行） |', 1)
assert s.count('| `now.html` | 21,785 | 11 |') == 1
s = s.replace('| `now.html` | 21,785 | 11 |', '| `now.html` | 21,801 | 11 |', 1)
assert s.count('R322 复算 406,327。') == 1
s = s.replace('R322 复算 406,327。', 'R322 复算 406,327。R323 复算 407,913。', 1)

BUL = (
    '- R323（2027-01-01）：`map.html` 轮次表接上第 322 行、到 106,476（新行 828 字节），'
    '两段「表已排到第 N 行」一起推 —— 上一段到第 322 行并续「第 322 行是 Round 323 补的」、'
    '下一段到第 321 行并续「第 321 行是 Round 322 补的」，各 34 字节；'
    '`now.html` 四卡从 317–320 换到 318–321、新卡 477 换掉 318 那行 464，'
    '台账句换到 `round-322.md` / 二百八十七份 / 一百七十三条 / 122,777 字节 / 第 322 行，到 21,801；'
    '`index.html` 的 `Latest` 补 R322 一段、到 41,636、末句改指 `round-322`，三页合计 406,327 → 407,913。'
    '这一轮核到的是注释行：载荷在本机带着三段分区注释、推上去省了，`diff` 报三处差异却全是注释，'
    '行为一字不差。'
)
assert s.rstrip('\n').endswith('站点第六节第 321 行是表行账。')
s = s.rstrip('\n') + '\n\n' + BUL + '\n'
SNA.write_text(s, encoding='utf-8')

print('rm', len(r.encode()), 'sna', len(s.encode()))
