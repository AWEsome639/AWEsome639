import os, sys, pathlib, subprocess

def die(m):
    print('FAIL ' + m)
    sys.exit(1)

def one(s, old, new, tag):
    n = s.count(old)
    if n != 1:
        die('%s count=%d' % (tag, n))
    return s.replace(old, new)

# ---------- publish-checks ----------
p = pathlib.Path('docs/publish-checks.md')
s = p.read_text(encoding='utf-8')

if 'Round 300' in s:
    die('publish-checks already has R300')

T1 = ('整百轮没有换做法。Round 300 只是将三百轮的截面另收一页：`docs/rounds/three-hundred.md`，'
      '3,332 字节，写份数、页面、节奏与几件没做的事。这页不进「十六页合计」——那个合计从头就只算站点十六页正文，'
      '`sitemap.xml`、`robots.txt`、`favicon.svg` 与 `tools/` 都算在外，仓里的文档更不算。'
      '为什么不并进去：合计的意义是「页面重量」，多一分文档就少一分可比性；三千多字节的档案若混进合计，'
      '往后的增减就读不出是页面胖了还是档案多了。这一条此后照办：文档新建、档案新建，都只在单轮档案里记自己的字节。')

T2 = ('自指的字不只出现在页里。`now.html` 那句台账写着补记页的一百五十行与 90,316 字节，'
      '而这个数是主页仓另一笔的产物；于是写站点的三页之前，得先等索引两页落地、量出真数。'
      '这一轮索引先落（`0364760`，90,316 与 106,118），站点随后（`b4532da`），次序与前几轮一致，'
      '干跑的三个数与落地全等：83,410 / 21,733 / 29,811。')

T3 = ('还有一处值得记：`now.html` 连着三轮变短（−115、−88、−131）。原因不在写法，在「四卡」这个窗口本身——'
      '被挤出去的那张是三轮之前那轮，而那一轮往往正是当时做得最多的；新补的那张只写一轮的事，自然短些。'
      '所以这个页不进则退，与「改得好不好」无关；台账照实记负数，也不必隔几轮就补一次长句将数拉回来。')

body = s.rstrip('\n') + '\n\n' + T1 + '\n\n' + T2 + '\n\n' + T3 + '\n'
p.write_text(body, encoding='utf-8')
print('publish-checks %d' % len(body.encode('utf-8')))

# ---------- shortlink-inventory ----------
q = pathlib.Path('docs/shortlink-inventory.md')
t = q.read_text(encoding='utf-8')

t = one(t, '时点：Round 299（2027-01-01）', '时点：Round 300（2027-01-01）', 'inventory time point')
t = one(t, '页面合计 371,627 字节', '页面合计 372,888 字节', 'inventory total')
t = one(t, '| `map.html` | 82,655 | 24 | 22 |', '| `map.html` | 83,410 | 24 | 22 |', 'inventory map row')
t = one(t, '| `now.html` | 21,864 | 26 | 24 |', '| `now.html` | 21,733 | 26 | 24 |', 'inventory now row')
t = one(t, '| `index.html` | 29,174 | 19 | 18 |', '| `index.html` | 29,811 | 19 | 18 |', 'inventory index row')

LAST = ('三页合计 370,503 → 371,627（+1,124），短链一处未增，仍是二百六十七处、逐页相加 232、去重 171。')
BULLET = ('- Round 300 换数到 R300 截面：`map.html` 接上第 299 行、表后句改到第 299 行并注明这一行是 R300 补的、'
          '到 83,410（长 755 字节）；`now.html` 的四张卡从 295–298 换到 296–299，台账句推到 '
          '`round-299.md` / 二百六十四份 / 一百五十行 / 90,316 字节、到 21,733（短 131 字节，'
          '连着三轮都是删去的那张更长）；`index.html` 的 `Latest` 补 R299 一段并接了三百轮那页、'
          '末句改指 `round-299`、到 29,811（长 637 字节）；三页同一笔 `b4532da`。'
          '短链一处未增，仍是二百六十七处、逐页相加 232、去重 171。'
          '十六页合计 371,627 → 372,888（+1,261）。')
t = one(t, LAST, LAST + '\n' + BULLET, 'inventory last bullet')
q.write_text(t, encoding='utf-8')
print('shortlink-inventory %d' % len(t.encode('utf-8')))

if os.environ.get('DRY'):
    sys.exit(0)

subprocess.check_call(['git', 'add', 'docs/publish-checks.md', 'docs/shortlink-inventory.md'])
subprocess.check_call(['git', 'commit', '-q', '-m', 'docs: ledgers A to round 300'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'main'])
print('pushed')
