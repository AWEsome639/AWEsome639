import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SL = os.path.join(ROOT, 'docs/shortlink-inventory.md')
PC = os.path.join(ROOT, 'docs/publish-checks.md')

BULLET = (
    '- Round 301 换数到 R301：`map.html` 接上第 300 行、表后句改到第 300 行并注明这一行是 R301 补的、到 84,356'
    '（长 946 字节，整百那一行最长）；`now.html` 的四张卡从 296–299 换到 297–300，台账句推到 `round-300.md` / '
    '二百六十五份 / 一百五十一条 / 91,795 字节、到 21,740（长 7 字节）；`index.html` 的 `Latest` 补 R300 一段、'
    '末句改指 `round-300`、到 30,132；三页合计 372,888 → 374,162（+1,274）。短链仍二百六十七处，这一轮一张未增。'
)

P1 = (
    '**runner 的 `run` 段别写成单行。** Round 301 两支 runner 都写成 `- run: git config … && git commit -m "docs: index '
    'two pages to round 300" && git push` 这样一行。命令本身没错，坏在那一行是 YAML 的 plain 标量，而里面出现了 `: `'
    '——commit message 的冒号加空格。YAML 在那里就断句，整份文件解析失败，Actions 连一次运行都不登记；推文件的那一笔'
    '却照样成功，回执干干净净。于是看起来像「运行没过」，其实是「根本没跑」。判据很简单：先在本地将那份 yml 交给解析器'
    '解一遍（`python3 -c "import yaml,sys;yaml.safe_load(open(sys.argv[1]))" …`），解不开就是没跑；写的时候一律用 '
    '`run: |` 块标量，多行比单行稳。'
)

P2 = (
    '**卡住先看文件本身，别急着重推。** 同一轮两支 runner 卡在同一个写法上，正是「问题在写法、不在某一次偶发」的证据。'
    '改过 `run: |` 再推，两支都在九十秒内落库，字节与干跑全等。重推一份没改过的 yml 不会变好——若不是内容变了，'
    'push 事件的路由也收不到新的触发。'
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


s = read(SL)
assert s.count('时点：Round 300（2027-01-01）。') == 1
s = s.replace('时点：Round 300（2027-01-01）。', '时点：Round 301（2027-01-01）。')
assert s.count('页面合计 372,888 字节。') == 1
s = s.replace('页面合计 372,888 字节。', '页面合计 374,162 字节。')
for a, b in (('| `map.html` | 83,410 | 24 | 22 |', '| `map.html` | 84,356 | 24 | 22 |'),
             ('| `now.html` | 21,733 | 26 | 24 |', '| `now.html` | 21,740 | 26 | 24 |'),
             ('| `index.html` | 29,811 | 19 | 18 |', '| `index.html` | 30,132 | 19 | 18 |')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
lines = s.split('\n')
i = [k for k, l in enumerate(lines) if l.startswith('- Round 300 换数到 R300 截面：')]
assert len(i) == 1, i
lines.insert(i[0] + 1, BULLET)
s2 = '\n'.join(lines)
assert s2.count('- Round 301 换数到 R301：') == 1
assert s2.count('84,356') >= 2
out(SL, s2)

p = read(PC)
assert 'runner 的 `run` 段别写成单行' not in p
p2 = p.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n'
assert p2.count('runner 的 `run` 段别写成单行') == 1
out(PC, p2)
