import io

RM = 'docs/reading-map.md'
NA = 'docs/site-nav-audit.md'

P299 = 'Round 299 再往下一格：主页索引两页接上第 298 行、到 89,031 与 105,421（`580e3f4`），站点三页一比到 82,655 / 21,864 / 29,174（`ec1c4ee`）——`now.html` 又短了 88 字节，删去的第 294 张卡比新补的第 298 张长；四份描述型台账分两支收到十六页合计 370,503 → 371,627，其中核对单 33,751 → 35,414、短链总账 29,994 → 30,600（`3aa2112`）。这一轮另记一句：新写的句子干跑照样准，失准只在写完又手工改稿之时。'

NA_B = '- R299（2027-01-01）：`map.html` 轮次表接上第 298 行、到 82,655，`now.html` 的四张卡换到 295–298、到 21,864（删掉的第 294 张比新卡长，页又短了 88 字节），`index.html` 的 `Latest` 补 R298 一段、末句改指 `round-298`、到 29,174（三页同笔 `ec1c4ee`）；本表十六行的字节跟着换，nav 条数与缺口一欄未动，十六页合计到 371,627。'


def rd(p):
    return io.open(p, encoding='utf-8').read()


def wr(p, s):
    io.open(p, 'w', encoding='utf-8', newline='').write(s)


import subprocess

s = rd(RM)
pairs = [
    ('（Round 298）的 `wc -c` 实测值', '（Round 299）的 `wc -c` 实测值'),
    ('| 首页 | `index.html` | 28,780 | `d0f200b` |', '| 首页 | `index.html` | 29,174 | `ec1c4ee` |'),
    ('| Map | `map.html` | 81,837 | `d0f200b` |', '| Map | `map.html` | 82,655 | `ec1c4ee` |'),
    ('| Now | `now.html` | 21,952 | `d0f200b` |', '| Now | `now.html` | 21,864 | `ec1c4ee` |'),
    ('| 104,658 字节 | 一轮一行，表体止于第 297 行 |', '| 105,421 字节 | 一轮一行，表体止于第 298 行 |'),
    ('| 87,839 字节，表行一百四十八条（含表头两行，数据 153–297，', '| 89,031 字节，表行一百四十九条（含表头两行，数据 153–298，'),
]
for old, new in pairs:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
s = s.rstrip('\n') + '\n' + P299 + '\n'
wr(RM, s)
print('reading-map', len(s.encode('utf-8')))

s = rd(NA)
pairs = [
    ('| `index.html` | 28,780 | 16 | — |', '| `index.html` | 29,174 | 16 | — |'),
    ('| `map.html` | 81,837 | 12 |', '| `map.html` | 82,655 | 12 |'),
    ('| `now.html` | 21,952 | 11 |', '| `now.html` | 21,864 | 11 |'),
    ('R298 补第 297 行） |', 'R298 补第 297 行，R299 补第 298 行） |'),
    ('R298 复算 370,503。', 'R298 复算 370,503，R299 复算 371,627。'),
]
for old, new in pairs:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
s = s.rstrip('\n') + '\n' + NA_B + '\n'
wr(NA, s)
print('nav-audit', len(s.encode('utf-8')))

subprocess.check_call(['git', 'add', RM, NA])
subprocess.check_call(['git', 'commit', '-q', '-m', 'docs: ledgers B to round 299'])
subprocess.check_call(['git', 'push', '-q', 'origin', 'HEAD:main'])
print('pushed')
