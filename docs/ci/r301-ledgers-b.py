import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RM = os.path.join(ROOT, 'docs/reading-map.md')
NA = os.path.join(ROOT, 'docs/site-nav-audit.md')

PARA = (
    'Round 301 将这一轮又验了一遍，顺便换了个坑：主页索引两页接上第 299 行、到 91,795 与 106,790（`efeebb6`），'
    '站点三页一比到 84,356 / 21,740 / 30,132（`da4f5be`）——`now.html` 这回长 7 字节，是连着三轮变短之后第一次回长，'
    '新补的第三百轮那张比挤掉的第二百九十六张多了一句；四份描述型台账分两支收到十六页合计 372,888 → 374,162，'
    '其中核对单 36,939 → 38,070、短链总账 31,268 → 31,811（`dcdfa56`）。这一轮的错在两支 runner 的写法上：'
    '`run` 段写成一行、里面有 commit message 的 `: `，YAML 就断句，Actions 连运行都不登记，推文件那笔却照样成功；'
    '换成 `run: |` 块标量重推，九十秒内落库。这件事写进了核对单末两段。'
)

NA_NOTE_ADD = '，R301 补第 300 行'

NA_BULLET = (
    '- R301（2027-01-01）：`map.html` 轮次表接上第 300 行、到 84,356（整百那一行最长，946 字节），'
    '`now.html` 的四张卡换到 297–300、到 21,740（这回长 7 字节，连着三轮变短之后第一次回长），'
    '`index.html` 的 `Latest` 补 R300 一段、末句改指 `round-300`、到 30,132（三页同笔 `da4f5be`）；'
    '本表十六行的字节跟着换，nav 条数一处未动，仍是 11 与 16 两档。'
)


def read(p):
    with open(p, 'rb') as f:
        return f.read().decode('utf-8')


def out(p, s):
    if os.environ.get('DRY'):
        print('%s %d' % (os.path.basename(p), len(s.encode('utf-8'))))
        return
    with open(p, 'wb') as f:
        f.write(s.encode('utf-8'))


r = read(RM)
assert r.count('当轮（Round 300）的 `wc -c` 实测值') == 1
r = r.replace('当轮（Round 300）的 `wc -c` 实测值', '当轮（Round 301）的 `wc -c` 实测值')
for a, b in (
    ('| 首页 | `index.html` | 29,811 | `b4532da` |', '| 首页 | `index.html` | 30,132 | `da4f5be` |'),
    ('| Map | `map.html` | 83,410 | `b4532da` |', '| Map | `map.html` | 84,356 | `da4f5be` |'),
    ('| Now | `now.html` | 21,733 | `b4532da` |', '| Now | `now.html` | 21,740 | `da4f5be` |'),
    ('| 主索引 | 同仓 `docs/rounds/README.md` | 106,118 字节 | 一轮一行，表体止于第 299 行 |',
     '| 主索引 | 同仓 `docs/rounds/README.md` | 106,790 字节 | 一轮一行，表体止于第 300 行 |'),
    ('| 补记 | 同仓 `docs/rounds/index-tail.md` | 90,316 字节，表行一百五十条（含表头两行，数据 153–299，另有一行是第 225 行的归属订正）',
     '| 补记 | 同仓 `docs/rounds/index-tail.md` | 91,795 字节，表行一百五十一条（含表头两行，数据 153–300，另有一行是第 225 行的归属订正）'),
):
    assert r.count(a) == 1, a
    r = r.replace(a, b)
r1 = r.rstrip('\n') + '\n\n' + PARA + '\n'
assert r1.count('Round 301 将这一轮又验了一遍') == 1
out(RM, r1)

n = read(NA)
for a, b in (
    ('| `index.html` | 29,811 | 16 | — |', '| `index.html` | 30,132 | 16 | — |'),
    ('| `map.html` | 83,410 | 12 |', '| `map.html` | 84,356 | 12 |'),
    ('| `now.html` | 21,733 | 11 | — （首页写作 `./`） |', '| `now.html` | 21,740 | 11 | — （首页写作 `./`） |'),
):
    assert n.count(a) == 1, a
    n = n.replace(a, b)
assert n.count('R300 补第 299 行） |') == 1
n = n.replace('R300 补第 299 行） |', 'R300 补第 299 行' + NA_NOTE_ADD + '） |')
assert n.count('R300 复算 372,888。') == 1
n = n.replace('R300 复算 372,888。', 'R300 复算 372,888，R301 复算 374,162。')
lines = n.split('\n')
i = [k for k, l in enumerate(lines) if l.startswith('- R300（2027-01-01）：`map.html` 轮次表接上第 299 行')]
assert len(i) == 1, i
lines.insert(i[0] + 1, NA_BULLET)
n2 = '\n'.join(lines)
assert n2.count('R301 复算 374,162') == 1
assert n2.count('- R301（2027-01-01）') == 1
out(NA, n2)
