import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PUB = ROOT / 'docs/publish-checks.md'
SLI = ROOT / 'docs/shortlink-inventory.md'

HEAD = '### Round 353'
P1 = (
    '这一轮三页共长 1,712 字节。`map.html` 接上第 352 行（新行 1,030 字节、连换行 1,031），到 137,768；'
    '两段表后句各续一句并推到 352 与 351，各 34 字节、合 68。`now.html` 四张卡换 352–349（新卡 536 字节，'
    '挤掉的 348 那张 563），台账句五处换字（`round-352.md` / 三百一十七份 / 二百零三条 / '
    '十六万一千二百九十五字节 / 第 352 行）由 391 到 406，净短 12，到 22,083。`index.html` 的 `Latest` '
    '段末续 R352 一段 625 字节，末行两处改指 `round-352`，到 61,387。'
)
P2 = (
    '索引两页先落地：补记页 160,007 → 161,295（新行 1,287 字节，插在第 351 行之后、表后订正条之前），'
    '主索引 166,292 → 167,753（份数句到「Round 36 到 Round 352，共三百一十七份」，同行末续 R352 段 '
    '1,026 字节，表体接上 `| 352 |` 行 433 字节）。落地 161,295 与 167,753，与干跑一字不差。'
)
P3 = (
    '这一轮两处坑都落在「新段自己写自己」上。一处是首页末尾追加的新段引了旧档案名，'
    '「旧名改指后全页归零」这条老断言就不再成立，真值是一；另一处是键入通道将「不照表头抄」的「抄」'
    '写成「拄」，两字同为三字节、`wc -c` 完全一样，只有 `cmp` 抓得到，处理是同路径带 blob sha 再推一笔改字形。'
)
P4 = (
    '这一轮两处常数仍是现量：`map.html` 行数 609 → 610（`wc -l` 计法），以 `<tr><td>` 开头的行 '
    '239 → 240、同一串当子串 363 → 364。'
)
P5 = '十六页合计按现量相加：457,460 → 459,172。'

SLISE = (
    'Round 353 三页再长 1,712 字节：`map.html` 接上第 352 行（新行 1,030 字节、连换行 1,031，'
    '两段表后句各续一句并推到 352 与 351，合 68），到 137,768；`now.html` 四张卡换 352–349'
    '（新卡 536 换掉 348 那张 563，台账句 391 → 406），净短 12，到 22,083；`index.html` 的 `Latest` '
    '段末续 R352 一段 625 字节，到 61,387。十六页合计 457,460 → 459,172。页面所引图床短链皆为三十天'
    '签名票据，到期需替换。'
)

p = PUB.read_text()
assert p.endswith('\n')
assert len(p.encode()) == 96171, len(p.encode())
assert p.count('456,020') == 2
assert p.count('457,460') == 1
assert p.count('459,172') == 0
assert p.count('### Round 352') == 1
assert p.count('这一轮的坑有四处') == 8
po = p.rstrip('\n') + '\n\n' + HEAD + '\n\n' + P1 + '\n\n' + P2 + '\n\n' + P3 + '\n\n' + P4 + '\n\n' + P5 + '\n'
assert po.count('457,460') == 2
assert po.count('459,172') == 1
assert po.count('### Round 353') == 1
assert po.endswith(P5 + '\n')
print('pub', 96171, '->', len(po.encode()))

s = SLI.read_text()
assert s.endswith('\n')
assert len(s.encode()) == 63120, len(s.encode())
assert s.count('457,460') == 2
assert s.count('456,020') == 2
assert s.count('459,172') == 0
S = s.split('\n')
assert S[2].startswith('时点：Round 352（2027-01-01）')
assert S[10].startswith('| `map.html` | 136,669 |')
assert S[13].startswith('| `now.html` | 22,095 |')
assert S[15].startswith('| `index.html` | 60,762 |')
assert S[-1] == '' and S[-2] == ''
assert S[-3].startswith('Round 352 三页再长 1,440 字节')
S[2] = S[2].replace('Round 352', 'Round 353').replace('457,460', '459,172')
S[10] = S[10].replace('136,669', '137,768')
S[13] = S[13].replace('22,095', '22,083')
S[15] = S[15].replace('60,762', '61,387')
so = '\n'.join(S[:-2]).rstrip('\n') + '\n\n' + SLISE + '\n\n'
assert so.count('459,172') == 2
assert so.count('457,460') == 2
assert so.endswith('\n\n')
assert so.count('Round 353') == 2
print('sli', 63120, '->', len(so.encode()), 'seg', len(SLISE.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PUB.write_text(po)
SLI.write_text(so)
