import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / 'docs/reading-map.md'
NA = ROOT / 'docs/site-nav-audit.md'

r = RM.read_text()
assert r.endswith('\n')
assert len(r.encode()) == 99748, len(r.encode())
RL = r.split('\n')
assert RL[4].startswith('表里的字节数是 2027-01-01 当轮（Round 342）'), RL[4][:40]
RL[4] = RL[4].replace('（Round 342）', '（Round 343）')
assert RL[12] == '| 首页 | `index.html` | 54,176 | `017b41e` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |'
RL[12] = RL[12].replace('| 54,176 | `017b41e` |', '| 54,907 | `1b11e62` |')
assert RL[19].startswith('| Map | `map.html` | 125,661 | `017b41e` |')
RL[19] = RL[19].replace('| 125,661 | `017b41e` |', '| 126,759 | `1b11e62` |')
assert RL[20].startswith('| Now | `now.html` | 22,139 | `017b41e` |')
RL[20] = RL[20].replace('| 22,139 | `017b41e` |', '| 22,125 | `1b11e62` |')
assert RL[50] == '| 主索引 | 同仓 `docs/rounds/README.md` | 153,952 字节 | 一轮一行，表体止于第 341 行 |'
RL[50] = '| 主索引 | 同仓 `docs/rounds/README.md` | 155,099 字节 | 一轮一行，表体止于第 342 行 |'
assert RL[51].startswith('| 补记 | 同仓 `docs/rounds/index-tail.md` | 147,280 字节，表行一百九十二条')
RL[51] = (RL[51].replace('147,280 字节', '148,409 字节')
                 .replace('表行一百九十二条', '表行一百九十三条')
                 .replace('数据 153–341', '数据 153–342'))
assert RL[52] == '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 341 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |'
RL[52] = '| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 342 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |'
assert RL[54].count('（79,006 字节）') == 1 and RL[54].count('（56,944 字节）') == 1
RL[54] = RL[54].replace('（79,006 字节）', '（80,783 字节）').replace('（56,944 字节）', '（57,526 字节）')
SITE = ('站点三页这一轮到 126,759 / 22,125 / 54,907（`1b11e62`），十六页合计 441,725。'
        '`map.html` 接上第 342 行、两段表后句推到 342 与 341；`now.html` 四张卡从 341–338 换到 342–339，'
        '台账句换到 `round-342.md` / 三百零七份 / 一百九十三条 / 148,409 字节 / 第 342 行；'
        '`index.html` 的 `Latest` 补 R342 一段、末句改指 `round-342`。')
IDXP = ('索引两页这一轮接上第 342 行：补记页 147,280 → 148,409、主索引 153,952 → 155,099（`457bc8c`）。'
        '主索引那一行末尾仍是那句指路的，`sums-audit.md` 一并写在同一行里，读者从索引页就能拐到对账页去。')
r_out = '\n'.join(RL).rstrip('\n') + '\n\n' + SITE + '\n\n' + IDXP + '\n'
assert r_out.count('441,725') == 1, r_out.count('441,725')
assert r_out.count('1b11e62') == 4, r_out.count('1b11e62')
assert r_out.count('017b41e') == 1, r_out.count('017b41e')
assert r_out.count('80,783') == 1 and r_out.count('57,526') == 1
print('reading-map', 99748, '->', len(r_out.encode()))

s = NA.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 53517, len(s.encode())
NL = s.split('\n')
assert NL[10] == '| `index.html` | 54,176 | 16 | — |', repr(NL[10])
NL[10] = '| `index.html` | 54,907 | 16 | — |'
assert NL[17].count('| 125,661 |') == 1 and NL[17].endswith('，R342 补第 341 行） |')
NL[17] = NL[17].replace('| 125,661 |', '| 126,759 |').replace('，R342 补第 341 行） |', '，R342 补第 341 行，R343 补第 342 行） |')
assert NL[20] == '| `now.html` | 22,139 | 11 | — （首页写作 `./`） |', repr(NL[20])
NL[20] = '| `now.html` | 22,125 | 11 | — （首页写作 `./`） |'
assert NL[55].endswith('R341 复算 438,296。R342 复算 439,910。'), NL[55][-60:]
NL[55] = NL[55] + 'R343 复算 441,725。'
NEW = ('Round 343 三页一笔、两仓次序照旧：`map.html` 接上第 342 行（新行 1,029 字节、连换行 1,030，'
       '两段表后句各续一句并推到 342 与 341），`now.html` 四张卡从 341–338 换到 342–339、'
       '新卡 555 换掉 338 那行 569、台账句字节相抵为零，全页到 22,125，`index.html` 的 `Latest` '
       '补 R342 一段与末句改指，到 54,907；三页 201,976 → 203,791，十六页 441,725；'
       '这一轮的坑：两段表后句里的「第 339 行是 Round 340 补的」两段各住一枚、链子重叠一段，'
       '一次 `replace` 扫全页会把两段串尾改乱，须按行号分开改。')
assert NL[-1] == ''
NL = NL[:-1] + [NEW, '']
n_out = '\n'.join(NL)
assert n_out.count('441,725') == 2, n_out.count('441,725')
assert n_out.count('439,910') == 2, n_out.count('439,910')
print('site-nav-audit', 53517, '->', len(n_out.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

RM.write_text(r_out)
NA.write_text(n_out)
