import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

def sz(p):
    return len(p.read_bytes())

RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'
SU = ROOT / 'docs/rounds/sums-audit.md'

# ---------- reading-map ----------
rm_before = sz(RM)
rm = RM.read_text()
assert rm.count('（Round 359）') == 1, rm.count('（Round 359）')
rm = rm.replace('（Round 359）', '（Round 360）', 1)

pairs = [
 ('| 首页 | `index.html` | 65,134 | `14c94df` |', '| 首页 | `index.html` | 65,925 | `6a3eaaf` |'),
 ('| Map | `map.html` | 144,296 | `14c94df` |', '| Map | `map.html` | 145,458 | `6a3eaaf` |'),
 ('| Now | `now.html` | 21,809 | `14c94df` |', '| Now | `now.html` | 21,809 | `6a3eaaf` |'),
 ('| 主索引 | 同仓 `docs/rounds/README.md` | 175,021 字节 | 一轮一行，表体止于第 358 行 |',
  '| 主索引 | 同仓 `docs/rounds/README.md` | 176,277 字节 | 一轮一行，表体止于第 359 行 |'),
 ('| 补记 | 同仓 `docs/rounds/index-tail.md` | 168,386 字节，表行二百零九条（含表头两行，数据 153–358，另有一行是第 225 行的归属订正） |',
  '| 补记 | 同仓 `docs/rounds/index-tail.md` | 169,656 字节，表行二百一十条（含表头两行，数据 153–359，另有一行是第 225 行的归属订正） |'),
 ('| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 358 行 |',
  '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 359 行 |'),
 ('`docs/publish-checks.md`（107,192 字节）', '`docs/publish-checks.md`（108,846 字节）'),
 ('`docs/shortlink-inventory.md`（67,089 字节）', '`docs/shortlink-inventory.md`（67,741 字节）'),
]
for old, new in pairs:
    assert rm.count(old) == 1, (old[:40], rm.count(old))
    rm = rm.replace(old, new, 1)

RM_S1 = ('站点三页这一轮到 145,458 / 21,809 / 65,925（`6a3eaaf`），十六页合计 471,126。'
         '`map.html` 接上第 359 行、两段表后句推到 359 与 358；`now.html` 四张卡换 359–356、'
         '台账句到第 359 行；`index.html` 的 `Latest` 续 R359 段、末行改指 `round-359`；'
         '三页 231,239 → 233,192。')
RM_S2 = ('索引两页这一轮接上第 359 行：补记页 168,386 → 169,656、主索引 175,021 → 176,277（`f7a64c1`），'
         '份数句到三百二十四份。这一笔与上面三页的那一笔都迟了一轮才落库——`r360` 那两支 runner 的 '
         '`paths` 写成了载荷路径，Actions 一次也没跑；改正后重推，两仓数据笔逐笔落地。')

L = rm.split('\n')
assert L[-1] == '' and L[-2] == '', [repr(x)[:20] for x in L[-3:]]
rm_out = '\n'.join(L[:-2]).rstrip('\n') + '\n\n' + RM_S1 + '\n\n' + RM_S2 + '\n\n'
assert rm_out.count('471,126') == 1, rm_out.count('471,126')
RM.write_text(rm_out)

# ---------- site-nav-audit ----------
na_before = sz(NA)
na = NA.read_text()
na = na.replace('| `index.html` | 65,134 | 16 | — |', '| `index.html` | 65,925 | 16 | — |', 1)
assert '| `map.html` | 144,296 | 12 |' in na
na = na.replace('| `map.html` | 144,296 | 12 |', '| `map.html` | 145,458 | 12 |', 1)
assert 'R359 补第 358 行）' in na
na = na.replace('R359 补第 358 行）', 'R359 补第 358 行，R360 补第 359 行）', 1)
assert 'R359 复算 469,173。' in na
na = na.replace('R359 复算 469,173。', 'R359 复算 469,173，R360 复算 471,126。', 1)

NA_ROW = ('Round 360 三页一笔，落库迟了一轮（`6a3eaaf`）：`map.html` 接上第 359 行'
          '（新行 1,093 字节、连换行 1,094，两段表后句各续一句并推到 359 与 358），到 145,458；'
          '`now.html` 四张卡从 358–355 换到 359–356、新卡 485 换掉 355 那行 485、台账句由 406 到 406，'
          '全页到 21,809；`index.html` 的 `Latest` 补 R359 一段与末句改指，到 65,925；'
          '三页 231,239 → 233,192。')

M = na.split('\n')
idx = None
for i, line in enumerate(M):
    if line.startswith('Round 359 三页一笔'):
        idx = i
assert idx is not None, 'r359 row not found'
M = M[:idx + 1] + [NA_ROW] + M[idx + 1:]
na_out = '\n'.join(M)
assert na_out.count('471,126') == 1, na_out.count('471,126')
NA.write_text(na_out)

# ---------- sums-audit ----------
su_before = sz(SU)
su = SU.read_text()
SU_ROW = '| R360 | `6a3eaaf` | 65,925 | 145,458 | 21,809 | 471,126 | 471,126 | 0 |'
old359 = '| R359 | `14c94df` | 65,134 | 144,296 | 21,809 | 469,173 | 469,173 | 0 |'
assert su.count(old359) == 1, su.count(old359)
assert su.count('| R360 |') == 0
su = su.replace(old359, old359 + '\n' + SU_ROW, 1)
su_out = su
assert su_out.count('471,126') == 2, su_out.count('471,126')
SU.write_text(su_out)

print('reading-map', rm_before, '->', sz(RM), 'delta', sz(RM) - rm_before)
print('nav-audit  ', na_before, '->', sz(NA), 'delta', sz(NA) - na_before)
print('sums-audit ', su_before, '->', sz(SU), 'delta', sz(SU) - su_before)
print('row bytes', len(SU_ROW.encode()), 'nav row', len(NA_ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
