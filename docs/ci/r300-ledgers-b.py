import os, sys, pathlib, subprocess

def die(m):
    print('FAIL ' + m)
    sys.exit(1)

def one(s, old, new, tag):
    n = s.count(old)
    if n != 1:
        die('%s count=%d' % (tag, n))
    return s.replace(old, new)

# ---------- reading-map ----------
p = pathlib.Path('docs/reading-map.md')
s = p.read_text(encoding='utf-8')

s = one(s, '当轮（Round 299）的', '当轮（Round 300）的', 'rm time point')
s = one(s, '| 首页 | `index.html` | 29,174 | `ec1c4ee` |', '| 首页 | `index.html` | 29,811 | `b4532da` |', 'rm index row')
s = one(s, '| Map | `map.html` | 82,655 | `ec1c4ee` |', '| Map | `map.html` | 83,410 | `b4532da` |', 'rm map row')
s = one(s, '| Now | `now.html` | 21,864 | `ec1c4ee` |', '| Now | `now.html` | 21,733 | `b4532da` |', 'rm now row')
s = one(s, '105,421 字节 | 一轮一行，表体止于第 298 行', '106,118 字节 | 一轮一行，表体止于第 299 行', 'rm ledger main')
s = one(s, '89,031 字节，表行一百四十九条（含表头两行，数据 153–298，',
        '90,316 字节，表行一百五十条（含表头两行，数据 153–299，', 'rm ledger tail')

PARA = ('Round 300 用一个整百轮将交接面又验了一遍：主页索引两页接上第 298 行、到 90,316 与 106,118'
        '（`0364760`），站点三页一比到 83,410 / 21,733 / 29,811（`b4532da`）——`now.html` 连着第三轮变短，'
        '这次短 131 字节，被挤掉的第 295 张卡本就比新补的 299 张长；四份描述型台账分两支收到十六页合计 '
        '371,627 → 372,888，其中核对单 35,414 → 36,939、短链总账 30,600 → 31,268（`b8d7c9a`）。'
        '这一轮另新建一页 `docs/rounds/three-hundred.md` 3,332 字节（`458aa91`），'
        '只记三百轮的份数、页面与判据，不进十六页合计——那合计从头只算站点十六页正文。')
body = s.rstrip('\n') + '\n\n' + PARA + '\n'
p.write_text(body, encoding='utf-8')
print('reading-map %d' % len(body.encode('utf-8')))

# ---------- site-nav-audit ----------
q = pathlib.Path('docs/site-nav-audit.md')
t = q.read_text(encoding='utf-8')

t = one(t, '| `index.html` | 29,174 | 16 | — |', '| `index.html` | 29,811 | 16 | — |', 'nav index row')
t = one(t, '| `now.html` | 21,864 | 11 |', '| `now.html` | 21,733 | 11 |', 'nav now row')
t = one(t, '| `map.html` | 82,655 | 12 |', '| `map.html` | 83,410 | 12 |', 'nav map row')
t = one(t, 'R299 补第 298 行）', 'R299 补第 298 行，R300 补第 299 行）', 'nav map note')
t = one(t, 'R299 复算 371,627。', 'R300 复算 372,888。', 'nav total')

BUL = ('- R300（2027-01-01）：`map.html` 轮次表接上第 299 行、到 83,410，`now.html` 的四张卡换到 296–299、到 21,733'
       '（删掉的第 295 张比新卡长，页连着第三轮变短，这次 131 字节），`index.html` 的 `Latest` 补 R299 一段、'
       '末句改指 `round-299`、另接了三百轮那页、到 29,811（三页同笔 `b4532da`）；本表十六行的字节跟着换，'
       'nav 条数与缺口一栏未动，十六页合计到 372,888。另新建 `docs/rounds/three-hundred.md` 3,332 字节，'
       '不进合计、也不进本表。')
t = t.rstrip('\n') + '\n' + BUL + '\n'
q.write_text(t, encoding='utf-8')
print('site-nav-audit %d' % len(t.encode('utf-8')))

if os.environ.get('DRY'):
    sys.exit(0)

subprocess.check_call(['git', 'add', 'docs/reading-map.md', 'docs/site-nav-audit.md'])
subprocess.check_call(['git', 'commit', '-q', '-m', 'docs: ledgers B to round 300'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'main'])
print('pushed')
