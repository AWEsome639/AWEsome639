import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CHECKS = ROOT / 'docs/publish-checks.md'
LINKS = ROOT / 'docs/shortlink-inventory.md'

P1 = 'Round 342 三页再长 1,614 字节：`map.html` 接上第 341 行（新行 998 字节、连换行 999，两段表后句各续一句并推到 341 与 340，合 68），到 125,661（长 1,067）；`now.html` 四张卡从 340–337 换到 341–338，新卡 552 字节、挤掉的 337 那行 595，台账句五处替换净短三字节，相抵净短四十六字节，全页到 22,139；`index.html` 的 `Latest` 补 R341 一段并把末句改指 `round-341`，到 54,176（长 593）。三页 200,362 → 201,976，十六页 439,910。'
P2 = '这一轮接的旧账还是 `map.html` 两段表后句的生成办法：范围两头手写、不进替换；段内那两句「第 N 行是 Round M 补的」只往串尾续，两段差一轮的缺口照旧挂着，连着第二十轮。'
P3 = '另记索引两页落地 147,280 与 153,952，与干跑一字不差。'
P4 = '这一轮的坑是把上一轮那句「一句话同时住在两段里」又踏了一遍：头版将「第 340 行是 Round 341 补的」按全页一处写，其实这串只在后一段里；而「第 339 行是 Round 340 补的」两段各住一枚，一次 `replace` 扫全页就会把两段的串尾改乱，须按行号分开改。另有一处，`index.html` 末行的旧名头版猜还剩两处、真值零——改指之后旧名归零。'
P5 = '这一轮两处常数仍是现量：`map.html` 行数 599 → 600，以 `<tr><td>` 开头的行 228 → 229、同一串当子串 352 → 353。'

c = CHECKS.read_text()
assert c.endswith('\n')
assert len(c.encode()) == 77571, len(c.encode())
assert c.rstrip('\n').endswith('另记索引两页落地 146,186 与 152,877，与干跑一字不差。'), c[-60:]
outc = c.rstrip('\n') + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n' + P4 + '\n\n' + P5 + '\n'
assert outc.endswith('\n')
assert outc.count('Round 342') == 1
assert outc.count('439,910') == 1
print('publish-checks', 77571, '->', len(outc.encode()))

s = LINKS.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 56408, len(s.encode())
assert s.count('Round 341（2027-01-01）') == 1
assert s.count('页面合计 438,296 字节') == 1
assert s.count('438,296') == 2, s.count('438,296')
assert s.count('| `map.html` | 124,594 | 24 | 22 |') == 1
assert s.count('| `now.html` | 22,185 | 26 | 24 |') == 1
assert s.count('| `index.html` | 53,583 | 19 | 18 |') == 1
outs = s.replace('Round 341（2027-01-01）', 'Round 342（2027-01-01）')
outs = outs.replace('页面合计 438,296 字节', '页面合计 439,910 字节')
outs = outs.replace('| `map.html` | 124,594 | 24 | 22 |', '| `map.html` | 125,661 | 24 | 22 |')
outs = outs.replace('| `now.html` | 22,185 | 26 | 24 |', '| `now.html` | 22,139 | 26 | 24 |')
outs = outs.replace('| `index.html` | 53,583 | 19 | 18 |', '| `index.html` | 54,176 | 19 | 18 |')
outs = outs.rstrip('\n') + '\n\n' + P1 + '\n'
assert outs.count('439,910') == 2, outs.count('439,910')
assert outs.count('438,296') == 1
assert outs.count('Round 342') == 2, outs.count('Round 342')
assert outs.count('| `map.html` | 125,661 |') == 1
print('shortlink-inventory', 56408, '->', len(outs.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

CHECKS.write_text(outc)
LINKS.write_text(outs)
