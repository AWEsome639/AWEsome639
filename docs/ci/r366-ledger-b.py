import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SU = ROOT / 'docs/rounds/sums-audit.md'

# ---------- reading-map.md ----------
r = RM.read_text(encoding='utf-8')
assert r.count('2027-01-02 当轮（Round 364）') == 1, r.count('2027-01-02 当轮（Round 364）')
assert r.count('（112,202 字节）') == 1
assert r.count('（69,034 字节）') == 1
r = r.replace('2027-01-02 当轮（Round 364）', '2027-01-02 当轮（Round 366）')
r = r.replace('（112,202 字节）', '（114,154 字节）')
r = r.replace('（69,034 字节）', '（69,736 字节）')

L = r.split('\n')
hit = 0
for i, ln in enumerate(L):
    if ln.startswith('| 首页 | `index.html` | 66,636 | `7f5378b` |'):
        L[i] = ln.replace('66,636', '67,173').replace('`7f5378b`', '`62cdcd4`')
        hit += 1
    elif ln.startswith('| Map | `map.html` | 147,429 | `7f5378b` |'):
        L[i] = ln.replace('147,429', '148,259').replace('`7f5378b`', '`62cdcd4`')
        hit += 1
    elif ln.startswith('| Now | `now.html` | 21,967 | `7f5378b` |'):
        L[i] = ln.replace('21,967', '21,884').replace('`7f5378b`', '`62cdcd4`')
        hit += 1
assert hit == 3, hit
r = '\n'.join(L)

SEG1 = (
    '站点三页这一轮到 148,259 / 21,884 / 67,173（`62cdcd4`），十六页合计 475,250。'
    '`map.html` 接上第 362 行（761 字节、连换行 762），两段表后句一起推到 362 与 361；'
    '`now.html` 两张新卡换掉 `round-359`、`round-358` 两张，四卡 365–360、台账句净短 6；'
    '`index.html` 的 `Latest` 续 R364 与 R365 两段并改指 `round-365`；三页 236,032 → 237,316。'
)
SEG2 = (
    '索引两页这一轮接上第 362 行：补记页 172,263 → 173,520、主索引 177,128 → 177,624（`323fb9d`），'
    '份数句到三百二十七、表行二百一十条。前一轮 R365 只补台账（`bbaaebe`），站点与索引正文一个字节没动；'
    '那一轮另订正 `round-364.md` 三处估数为真数（`7b9cac4`）。'
)
r = r.rstrip('\n') + '\n\n' + SEG1 + '\n\n' + SEG2 + '\n'
RM.write_text(r, encoding='utf-8')

# ---------- site-nav-audit.md ----------
n = NA.read_text(encoding='utf-8')
assert n.count('| `index.html` | 66,636 | 16 | — |') == 1
assert n.count('| `map.html` | 147,429 | 12 |') == 1
assert n.count('| `now.html` | 21,967 | 11 |') == 1
assert n.count('R361 补第 360 行，R364 补第 361 行）') == 1
assert n.count('R362 复算 472,816，R363 复算 472,816，R364 复算 473,966。') == 1
n = n.replace('| `index.html` | 66,636 | 16 | — |', '| `index.html` | 67,173 | 16 | — |')
n = n.replace('| `map.html` | 147,429 | 12 |', '| `map.html` | 148,259 | 12 |')
n = n.replace('| `now.html` | 21,967 | 11 |', '| `now.html` | 21,884 | 11 |')
n = n.replace('R361 补第 360 行，R364 补第 361 行）', 'R361 补第 360 行，R364 补第 361 行，R366 补第 362 行）')
n = n.replace(
    'R362 复算 472,816，R363 复算 472,816，R364 复算 473,966。',
    'R362 复算 472,816，R363 复算 472,816，R364 复算 473,966，R365 复算 473,966，R366 复算 475,250。')

SEG_NA1 = (
    'Round 365 只补台账，五文件一笔落库（`bbaaebe`），站点正文未动，三页仍 147,429 / 21,967 / 66,636。'
)
SEG_NA2 = (
    'Round 366 三页一笔（`62cdcd4`）：`map.html` 接上第 362 行（761 字节、连换行 762，两段表后句各续 34 并一起推到 362 与 361），'
    '到 148,259；`now.html` 两张新卡（508 与 385）换掉 `round-359`、`round-358` 两张，四卡 365–360、台账句净短 6，全页到 21,884；'
    '`index.html` 的 `Latest` 段 49,013 → 49,550、续 R364 与 R365 两段，到 67,173；三页 236,032 → 237,316，十六页 473,966 → 475,250。'
    '四张卡跨着两轮没换过的那一轮，这一轮一并补上。'
)
n = n.rstrip('\n') + '\n\n' + SEG_NA1 + '\n\n' + SEG_NA2 + '\n'
NA.write_text(n, encoding='utf-8')

# ---------- sums-audit.md ----------
s = SU.read_text(encoding='utf-8')
ANCHOR = '| R364 | `7f5378b` | 66,636 | 147,429 | 21,967 | 473,966 | 473,966 | 0 |'
ROW = '| R366 | `62cdcd4` | 67,173 | 148,259 | 21,884 | 475,250 | 475,250 | 0 |'
assert s.count(ANCHOR) == 1
assert s.count('| R366 |') == 0
S = s.split('\n')
idx = S.index(ANCHOR)
S[idx + 1:idx + 1] = [ROW]
s2 = '\n'.join(S)
SU.write_text(s2, encoding='utf-8')

print('reading-map now', len(RM.read_text(encoding='utf-8').encode()))
print('site-nav now', len(NA.read_text(encoding='utf-8').encode()))
print('sums now', len(SU.read_text(encoding='utf-8').encode()))

if os.environ.get('DRY'):
    sys.exit(0)
