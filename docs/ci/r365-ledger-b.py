import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SU = ROOT / 'docs/rounds/sums-audit.md'

# ---------- reading-map.md ----------
r = RM.read_text(encoding='utf-8')
assert r.count('2027-01-01 当轮（Round 361）') == 1
assert r.count('（110,463 字节）') == 1
assert r.count('（68,352 字节）') == 1
r = r.replace('2027-01-01 当轮（Round 361）', '2027-01-02 当轮（Round 364）')
r = r.replace('（110,463 字节）', '（112,202 字节）')
r = r.replace('（68,352 字节）', '（69,034 字节）')

L = r.split('\n')
hit = 0
for i, ln in enumerate(L):
    if ln.startswith('| 首页 | `index.html` | 66,275 | `709b9f6` |'):
        L[i] = ln.replace('66,275', '66,636').replace('`709b9f6`', '`7f5378b`')
        hit += 1
    elif ln.startswith('| Map | `map.html` | 146,677 | `709b9f6` |'):
        L[i] = ln.replace('146,677', '147,429').replace('`709b9f6`', '`7f5378b`')
        hit += 1
    elif ln.startswith('| Now | `now.html` | 21,930 | `709b9f6` |'):
        L[i] = ln.replace('21,930', '21,967').replace('`709b9f6`', '`7f5378b`')
        hit += 1
assert hit == 3, hit
r = '\n'.join(L)

SEG1 = (
    '站点三页这一轮到 147,429 / 21,967 / 66,636（`7f5378b`），十六页合计 473,966。'
    '`map.html` 接上第 361 行、两段表后句一起推到 361 与 360；`now.html` 四张卡换 363–358、台账句到第 361 行；'
    '`index.html` 的 `Latest` 续 R363 一段并改指 `round-363`；三页 234,882 → 236,032。'
)
SEG2 = (
    '索引两页这一轮接上第 361 行：补记页 171,103 → 172,263、主索引 176,712 → 177,128（`2be6dbb`），'
    '份数句到三百二十六、表行二百零九条。前一轮 R363 只补台账（`5451570`），站点与索引正文一个字节没动。'
)
r = r.rstrip('\n') + '\n\n' + SEG1 + '\n\n' + SEG2 + '\n'
RM.write_text(r, encoding='utf-8')

# ---------- site-nav-audit.md ----------
n = NA.read_text(encoding='utf-8')
assert n.count('| `index.html` | 66,275 | 16 | — |') == 1
assert n.count('| `map.html` | 146,677 | 12 |') == 1
assert n.count('| `now.html` | 21,930 | 11 |') == 1
assert n.count('R361 补第 360 行）') == 1
assert n.count('R362 复算 472,816。') == 1
n = n.replace('| `index.html` | 66,275 | 16 | — |', '| `index.html` | 66,636 | 16 | — |')
n = n.replace('| `map.html` | 146,677 | 12 |', '| `map.html` | 147,429 | 12 |')
n = n.replace('| `now.html` | 21,930 | 11 |', '| `now.html` | 21,967 | 11 |')
n = n.replace('R361 补第 360 行）', 'R361 补第 360 行，R364 补第 361 行）')
n = n.replace('R362 复算 472,816。', 'R362 复算 472,816，R363 复算 472,816，R364 复算 473,966。')

SEG_NA1 = (
    'Round 363 只补台账，五文件一笔落库（`5451570`），站点正文未动，三页仍 146,677 / 21,930 / 66,275。'
)
SEG_NA2 = (
    'Round 364 三页一笔（`7f5378b`）：`map.html` 接上第 361 行（683 字节、连换行 684，两段表后句各续 34 并一起推到 361 与 360），'
    '到 147,429；`now.html` 四卡从 362–359 换到 363–358、新卡 520 换掉 486、台账句 403 → 406，全页到 21,967；'
    '`index.html` 的 `Latest` 段 48,652 → 49,013、续 R363 一段，到 66,636；三页 234,882 → 236,032，十六页 472,816 → 473,966。'
    'R361 修好的 `paths` 写法在这一轮又复验一次。'
)
n = n.rstrip('\n') + '\n\n' + SEG_NA1 + '\n\n' + SEG_NA2 + '\n'
NA.write_text(n, encoding='utf-8')

# ---------- sums-audit.md ----------
s = SU.read_text(encoding='utf-8')
ROW = '| R364 | `7f5378b` | 66,636 | 147,429 | 21,967 | 473,966 | 473,966 | 0 |'
assert s.count('| R362 | `709b9f6` | 66,275 | 146,677 | 21,930 | 472,816 | 472,816 | 0 |') == 1
assert s.count('| R364 |') == 0
S = s.split('\n')
idx = S.index('| R362 | `709b9f6` | 66,275 | 146,677 | 21,930 | 472,816 | 472,816 | 0 |')
S[idx + 1:idx + 1] = [ROW]
s2 = '\n'.join(S)
SU.write_text(s2, encoding='utf-8')

print('reading-map', len(r.encode()))
print('reading-map now', len(RM.read_text(encoding='utf-8').encode()))
print('site-nav now', len(NA.read_text(encoding='utf-8').encode()))
print('sums now', len(SU.read_text(encoding='utf-8').encode()))

if os.environ.get('DRY'):
    sys.exit(0)
