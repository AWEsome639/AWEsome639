import hashlib, pathlib

def sz(p): return len(pathlib.Path(p).read_bytes())
def s1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'docs/publish-checks.md': (28251, '9360a2b3c18630eb0257a15ca36b20c79085b724'),
    'docs/shortlink-inventory.md': (26612, '3b41296ef8929a71a1c0c09d384eeba12a06454c'),
}

PC_ADD = '''

Round 294 做的是一件很轻的事，但值得单记一段：三页页脚的月份从 `December 2026` 换成 `January 2027`。换的只有 `index.html`、`projects.html`、`writing.html` 三页，另十三页本来就没有这一行。每处短一字节（`December` 八字母换成 `January` 七字母，年份四位不动），所以三笔是 26,456 → 26,973、20,373 → 20,372、29,554 → 29,553，后两位是负数。

为什么值得记：这类「一个词换一个词」的改动最容易被略过——不进索引、不进台账，过几个月就没人说得出页脚停在哪个月。口径定成：凡页面上出现会过期的字（月份、年份、「最新」二字），改动就当作正文改动走同一套记账，字节照量，前后对照写进逐轮一行。'''

SH_ADD = '''
- Round 294 换数到 R294 截面：`map.html` 接上第 293 行、表后句改到第 293 行并注明这一行是 R294 补的、到 77,908（长 691 字节，几乎全在新增那一行）；`now.html` 的四张卡从 289–292 换到 290–293、到 21,934（比挤掉的 289 那张长 135 字节，四张卡各自的号数不变）；两页同一笔 `63c8cee`。`index.html` 的 `Latest` 末段补 R293 一笔、份数到 258、末句改指 `round-293`、到 26,973（`bcf4781`），同笔将页脚月份由 December 2026 改成 January 2027、短一字节；`projects.html` 与 `writing.html` 的页脚月份同改、各短一字节、到 20,372 与 29,553（`7697eb5`）；索引两页接上第 292 行、到 82,707 与 102,298（`0b05b5f`），主索引份数句推到 Round 293 / 二百五十八份。十六页合计 363,130 → 364,471（+691 +135 +517 -1 -1）。'''

OPS = {
    'docs/publish-checks.md': [
        ('看着像数据问题，其实是路径。', '看着像数据问题，其实是路径。' + PC_ADD),
    ],
    'docs/shortlink-inventory.md': [
        ('时点：Round 293（2027-01-01）', '时点：Round 294（2027-01-01）'),
        ('页面合计 363,130 字节', '页面合计 364,471 字节'),
        ('| `map.html` | 77,217 |', '| `map.html` | 77,908 |'),
        ('| `writing.html` | 29,554 |', '| `writing.html` | 29,553 |'),
        ('| `now.html` | 21,799 |', '| `now.html` | 21,934 |'),
        ('| `projects.html` | 20,373 |', '| `projects.html` | 20,372 |'),
        ('| `index.html` | 26,456 |', '| `index.html` | 26,973 |'),
        ('十六页合计 362,168 → 363,130（+558 +32 +372）。', '十六页合计 362,168 → 363,130（+558 +32 +372）。' + SH_ADD),
    ],
}

for p, (n, h) in EXPECT.items():
    assert sz(p) == n, (p, 'size', sz(p))
    assert s1(p) == h, (p, 'sha1', s1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        c = s.count(old)
        assert c == 1, (p, 'count', c, old[:40])
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
