import os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))


def rd(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        f.write(s)


# ---------- publish-checks.md ----------
p = 'docs/publish-checks.md'
s = rd(p)
para = (
    '**行首空白也是内容，锚先照原文取。** Round 302 写站点那支载荷时，'
    '`<ul class="now">` 那一处的断言写成 `l == \'<ul class="now">\'`，命中零处——页里那行前面还有四个空格。'
    '改成 `l.strip() == …` 才中。这类结构性锚串最容易在缩进上翻车：`grep -n` 看到的是行，`cat -A` 才看得到行首那几格与行尾的 `$`。'
    '判据仍旧是先干跑——`DRY=1 python3 载荷` 断言不响，就是锚没对上，改锚、不动文件。'
)
assert s.endswith('\n')
s2 = s.rstrip('\n') + '\n\n' + para + '\n'
wr(p, s2)
print('checks', len(s.encode()), '->', len(s2.encode()))

# ---------- shortlink-inventory.md ----------
p = 'docs/shortlink-inventory.md'
s = rd(p)
pairs = [
    ('时点：Round 301（2027-01-01）', '时点：Round 302（2027-01-01）'),
    ('页面合计 374,162 字节', '页面合计 375,633 字节'),
]
for a, b in pairs:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)

rows = [
    ('| `map.html` | 84,356 | 24 | 22 |', '| `map.html` | 85,284 | 24 | 22 |'),
    ('| `now.html` | 21,740 | 26 | 24 |', '| `now.html` | 21,782 | 26 | 24 |'),
    ('| `index.html` | 30,132 | 19 | 18 |', '| `index.html` | 30,633 | 19 | 18 |'),
]
for a, b in rows:
    assert s.count(a) == 1, (a, s.count(a))
    s = s.replace(a, b)

bullet = (
    '- Round 302 换数到 R302：`map.html` 接上第 301 行、表后句改到第 301 行并注明这一行是 R302 补的、到 85,284（长 928 字节）；'
    '`now.html` 的四张卡从 297–300 换到 298–301，台账句推到 `round-301.md` / 二百六十六份 / 一百五十二条 / 93,240 字节、'
    '到 21,782（长 42 字节）；`index.html` 的 `Latest` 补 R301 一段、末句改指 `round-301`、到 30,633；'
    '三页合计 374,162 → 375,633（+1,471）。短链仍二百六十七处，这一轮一张未增。'
)
s2 = s.rstrip('\n') + '\n' + bullet + '\n'
wr(p, s2)
print('shortlink', len(s.encode()), '->', len(s2.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
