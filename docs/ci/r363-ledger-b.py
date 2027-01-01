# Round 363 ledger B: reading-map + site-nav-audit + sums-audit
import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DOCS = ROOT / 'docs'
RND = DOCS / 'rounds'

# --- reading-map -------------------------------------------------------
rm = DOCS / 'reading-map.md'
R = rm.read_text().split('\n')

assert R[4].startswith('表里的字节数是'), R[4]
assert '\uff08Round 360\uff09' in R[4]
R[4] = R[4].replace('\uff08Round 360\uff09', '\uff08Round 361\uff09')

for idx, old, new in (
    (12, ('65,925', '6a3eaaf'), ('66,275', '709b9f6')),
    (19, ('145,458', '6a3eaaf'), ('146,677', '709b9f6')),
    (20, ('21,809', '6a3eaaf'), ('21,930', '709b9f6')),
):
    line = R[idx]
    assert old[0] in line and old[1] in line, (idx, line[:80])
    R[idx] = line.replace(old[0], new[0]).replace(old[1], new[1])

assert R[54].count('108,846') == 1 and R[54].count('67,741') == 1, R[54][:80]
R[54] = R[54].replace('108,846', '110,463').replace('67,741', '68,352')

RM_TAIL = """站点三页这一轮到 146,677 / 21,930 / 66,275（`709b9f6`），十六页合计 472,816。`map.html` 接上第 360 行、两段表后句一起推到 360 与 359；`now.html` 四张卡换 360–357、台账句到第 360 行；`index.html` 的 `Latest` 续 R360 段并改指 `round-360`；三页 233,192 → 234,882。

索引两页这一轮接上第 360 行：补记页 169,656 → 171,103、主索引 176,277 → 176,712（`6e7b6bf`），份数句到三百二十五、表行二百零八条。同一轮里 `r362` 两支 runner 一推即跑，七十五至八十五秒内落地，`cmp` 与干跑全等——R361 修好的 `paths` 写法在这一轮复验有效。"""

while R and R[-1] == '':
    R.pop()
assert R[-1] != ''
R_new = R + ['', RM_TAIL, '']
rm_txt = '\n'.join(R_new)
rm.write_text(rm_txt)

# --- site-nav-audit ----------------------------------------------------
na = DOCS / 'site-nav-audit.md'
N = na.read_text().split('\n')

assert N[10].startswith('| `index.html` | 65,925 |'), N[10]
N[10] = N[10].replace('65,925', '66,275')

assert N[17].startswith('| `map.html` | 145,458 |'), N[17][:40]
N[17] = N[17].replace('145,458', '146,677')
assert N[17].rstrip().endswith('，R360 补第 359 行） |'), N[17][-40:]
N[17] = N[17].rstrip()[:-len('，R360 补第 359 行） |')] + '，R360 补第 359 行，R361 补第 360 行） |'

assert N[20].startswith('| `now.html` | 21,809 |'), N[20][:40]
N[20] = N[20].replace('21,809', '21,930')

assert N[55].count('R360 复算 471,126。') == 1
N[55] = N[55].replace('R360 复算 471,126。', 'R360 复算 471,126，R361 复算 471,126，R362 复算 472,816。')

assert N[217].startswith('Round 360 三页一笔'), N[217][:30]
NA_A = 'Round 361 补落地：`6a3eaaf` 那笔的三页其实迟了一轮，`map.html` 145,458、`now.html` 21,809、`index.html` 65,925（三页 233,192），R361 的改动只在 runner 的 `paths` 上，站点正文这一轮没有新增字节。'
NA_B = 'Round 362 三页一笔（`709b9f6`）：`map.html` 接上第 360 行（新行 1,150 字节，两段表后句一起推到 360 与 359），到 146,677；`now.html` 四张卡从 359–356 换到 360–357、新卡 606 换掉 356 那行 485、台账句由 485 到 512，全页到 21,930；`index.html` 的 `Latest` 续 R360 段 350 字节、末行改指 `round-360`，到 66,275；三页 233,192 → 234,882，十六页 472,816。'
N = N[:218] + [NA_A, NA_B] + N[218:]

while N and N[-1] == '':
    N.pop()
N += ['']
na_txt = '\n'.join(N)
na.write_text(na_txt)

# --- sums-audit --------------------------------------------------------
sa = RND / 'sums-audit.md'
S = sa.read_text().split('\n')
hit = [i for i, ln in enumerate(S) if ln.startswith('| R360 | `6a3eaaf`')]
assert len(hit) == 1, hit
i = hit[0]
NEW_ROW = '| R362 | `709b9f6` | 66,275 | 146,677 | 21,930 | 472,816 | 472,816 | 0 |'
assert S[i + 1] == '', repr(S[i + 1])
S = S[:i + 1] + [NEW_ROW] + S[i + 1:]
sa_txt = '\n'.join(S)
sa.write_text(sa_txt)

print('reading-map', 110137, '->', len(rm_txt.encode()))
print('site-nav-audit', 63944, '->', len(na_txt.encode()))
print('sums-audit', 6015, '->', len(sa_txt.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
