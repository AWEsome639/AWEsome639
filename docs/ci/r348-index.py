import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TAIL = ROOT / 'docs/rounds/index-tail.md'
IDX = ROOT / 'docs/rounds/README.md'

ROW = (
    '| 347 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；'
    '主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、'
    '`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、'
    '`docs/rounds/round-347.md`、`docs/rounds/sums-audit.md` | '
    '索引两页接上第 346 行（补记页表行一百九十七 → 一百九十八条、主索引份数句推到 Round 347 / 三百一十二份）；'
    '站点三页一笔：map 补第 346 行、到 131,150，两段表后句一起推到 346 与 345，'
    'now 四卡换 346–343、台账句到 `round-346.md` / 三百一十一份 / 一百九十七条 / 153,602 字节 / 第 346 行、到 22,066，'
    '首页 `Latest` 补 R346 一段、到 57,567；四份描述型台账按现量口径收口到 448,717；'
    '末者建档 3,608，另在对账页表末补 R347 一行。'
    '这一轮的坑有四处：补记页那行又长了三十二字节（1,357 对 1,325），行宽须现量；'
    'map 两段表后句尾锚仍落在同一句「落点与一句话都取自」上、两段各住一枚，按行号分开改后各验一枚；'
    'now 台账句五处换字后字节完全持平（406 对 406），页面净短十三全从换卡出（542 对 555），只核台账句会误判这页没动；'
    '`count` 断言里站点短号若写成新的那枚，文件里必然零命中，该数的是旧短号。'
)

NOTE = (
    ' Round 347 六笔数据、两仓：索引两页接上第 346 行、到 153,602 与 159,899（`72d12a7`），份数句到三百一十二份；'
    '站点三页一笔到 131,150 / 22,066 / 57,567（`0460a54`），map 补第 346 行、两段表后句一起推到 346 与 345，now 四卡换 346–343；'
    '四份描述型台账按现量口径分两支收口到 448,717（`1981c6f` / `7283d18`），建档 3,608（`d830472`），'
    '另在对账页表末补 R347 一行（`9e3a497`）。'
    '另记：补记页那行又长三十二字节（1,357 对 1,325），行宽须现量；'
    'map 两段表后句尾锚同句、按行号分开改后各验一枚；'
    'now 台账句五处换字后字节完全持平（406 对 406）、页面净短十三全从换卡出（542 对 555），只核台账句会误判这页没动；'
    '`count` 里站点短号若写成新的那枚，文件里必然零命中，该数的是旧短号。'
)

MID_ROW = (
    '| 347 | 2027-01-01 | [round-347.md](round-347.md) | '
    '索引两页接上第 346 行：补记页 152,244 → 153,602、主索引 158,689 → 159,899、份数句到三百一十二份 | '
    '站点三页一笔：map 130,035 → 131,150、now 22,079 → 22,066、index 56,853 → 57,567；'
    '四份台账 87,743 / 60,080 / 102,991 / 56,836；十六页合计 448,717（现量口径） | '
    '`72d12a7` `0460a54` `1981c6f` `7283d18` `d830472` `9e3a497` |'
)

# ---- index-tail.md ----
s = TAIL.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 153602, len(s.encode())
assert ROW.count('\n') == 0
L = s.split('\n')
i = [k for k, l in enumerate(L) if l.startswith('| 346 | 站点 ')]
assert len(i) == 1, i
j = i[0]
assert L[j + 1] == '', repr(L[j + 1])
assert L[j + 2].startswith('> 订正'), repr(L[j + 2])[:40]
L.insert(j + 1, ROW)
out = '\n'.join(L)
assert out.count('| 347 |') == 1
assert out.count('153,602') == 1
assert out.endswith('\n')
print('index-tail', 153602, '->', len(out.encode()), 'row', len(ROW.encode()))

# ---- rounds/README.md ----
r = IDX.read_text()
assert r.endswith('\n')
assert len(r.encode()) == 159899, len(r.encode())
assert r.count('Round 36 到 Round 346，共三百一十一份') == 1
r = r.replace('Round 36 到 Round 346，共三百一十一份', 'Round 36 到 Round 347，共三百一十二份')
R = r.split('\n')
assert R[18].startswith('Round 36 到 Round 347，共三百一十二份，')
before = len(R[18].encode())
R[18] = R[18] + NOTE
assert R[18].endswith('该数的是旧短号。')
m = [k for k, l in enumerate(R) if l.startswith('| 346 | 2027-01-01 |')]
assert len(m) == 1, m
k = m[0]
assert R[k + 1] == '', repr(R[k + 1])
R.insert(k + 1, MID_ROW)
r2 = '\n'.join(R)
assert r2.count('| 347 |') == 1
assert r2.count('三百一十二份') == 3
assert r2.endswith('\n')
print('README', 159899, '->', len(r2.encode()), 'note', len(NOTE.encode()), 'line18', before, '->', len(R[18].encode()), 'row', len(MID_ROW.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

TAIL.write_text(out)
IDX.write_text(r2)
