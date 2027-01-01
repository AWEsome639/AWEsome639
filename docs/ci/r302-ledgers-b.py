import os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def rd(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


def sub1(s, a, b):
    assert s.count(a) == 1, (a, s.count(a))
    return s.replace(a, b)


# ---------- reading-map.md ----------
p = 'docs/reading-map.md'
s = rd(p)
s = sub1(s, '（Round 301）的 `wc -c` 实测值', '（Round 302）的 `wc -c` 实测值')
s = sub1(s, '| 首页 | `index.html` | 30,132 | `da4f5be` |', '| 首页 | `index.html` | 30,633 | `2956518` |')
s = sub1(s, '| Map | `map.html` | 84,356 | `da4f5be` |', '| Map | `map.html` | 85,284 | `2956518` |')
s = sub1(s, '| Now | `now.html` | 21,740 | `da4f5be` |', '| Now | `now.html` | 21,782 | `2956518` |')
s = sub1(s, '| 主索引 | 同仓 `docs/rounds/README.md` | 106,790 字节 | 一轮一行，表体止于第 300 行 |',
         '| 主索引 | 同仓 `docs/rounds/README.md` | 107,815 字节 | 一轮一行，表体止于第 301 行 |')
s = sub1(s, '| 补记 | 同仓 `docs/rounds/index-tail.md` | 91,795 字节，表行一百五十一条（含表头两行，数据 153–300，',
         '| 补记 | 同仓 `docs/rounds/index-tail.md` | 93,240 字节，表行一百五十二条（含表头两行，数据 153–301，')

para = (
    'Round 302 把这一轮又验了一遍，错处换了地方：这回不在 runner 的写法上，而在锚串的缩进上——'
    '站点载荷里 `<ul class="now">` 那一行前面还有四个空格，`l ==` 断言零命中，改成 `l.strip() ==` 才中；'
    '教训写进了核对单末段。索引两页接上第 300 行、到 93,240 与 107,815（`189689e`），'
    '站点三页一比到 85,284 / 21,782 / 30,633（`2956518`）——`now.html` 这回长 42 字节，'
    '四卡换 298–301，挤掉的那张比新卡短；四份描述型台账分两支收到十六页合计 374,162 → 375,633，'
    '其中核对单 38,070 → 38,573、短链总账 31,811 → 32,331（`4000cdb`）。'
)
s2 = s.rstrip('\n') + '\n\n' + para + '\n'
wr(p, s2)
print('reading-map', len(s.encode()), '->', len(s2.encode()))

# ---------- site-nav-audit.md ----------
p = 'docs/site-nav-audit.md'
s = rd(p)
s = sub1(s, '| `index.html` | 30,132 | 16 | — |', '| `index.html` | 30,633 | 16 | — |')
s = sub1(s, '| `now.html` | 21,740 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,782 | 11 | — （首页写作 `./`） |')
assert s.count('| `map.html` | 84,356 |') == 1
s = s.replace('| `map.html` | 84,356 |', '| `map.html` | 85,284 |')
s = sub1(s, 'R301 补第 300 行）', 'R301 补第 300 行，R302 补第 301 行）')
s = sub1(s, 'R301 复算 374,162。', 'R301 复算 374,162，R302 复算 375,633。')

bullet = (
    '- R302（2027-01-01）：`map.html` 轮次表接上第 301 行、到 85,284（长 928 字节），'
    '`now.html` 的四张卡换到 298–301、到 21,782（这回长 42 字节，挤掉的第 297 张比新卡短），'
    '`index.html` 的 `Latest` 补 R301 一段、末句改指 `round-301`、到 30,633（三页同笔 `2956518`）；'
    '本表十六行的字节跟着换，nav 条数一处未动，仍是 11 与 16 两档。'
)
s2 = s.rstrip('\n') + '\n' + bullet + '\n'
wr(p, s2)
print('nav-audit', len(s.encode()), '->', len(s2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
