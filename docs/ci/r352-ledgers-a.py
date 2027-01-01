import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# ---------- publish-checks.md ----------
PC = ROOT / 'docs/publish-checks.md'
SEC7 = [
    '### Round 352',
    '',
    '这一轮三页共长 1,440 字节。`map.html` 接上第 351 行（新行 974 字节、连换行 975），到 136,669；'
    '两段表后句各续一句并推到 351 与 350，各 34 字节、合 68。`now.html` 四张卡从 350–347 换到 351–348，'
    '新卡 563 字节、挤掉 347 那行 551，台账句五处换字净短 6，到 22,095。`index.html` 的 `Latest` 补 R351 一段 391 字节，'
    '末行改指第 351 轮，到 60,762。三笔相加 1,043 + 6 + 391 = 1,440，与现量对得上。',
    '',
    '索引两页先落地：补记页 159,003 → 160,007（新行 1,003 字节，插在第 350 行之后、表后订正条之前），'
    '主索引 165,087 → 166,292（份数句到「Round 36 到 Round 351，共三百一十六份」，同行末续 R351 段 771 字节，'
    '表体接上 `| 351 |` 行 433 字节）。落地 160,007 与 166,292，与干跑一字不差。',
    '',
    '这一轮只栽了一处，还是在计数上。补记页的数据行自 R348 起写成三列，行里只住四个管道，表头仍是五个；'
    '断言按表头的五枚写，头一次干跑就红在 `out2.count(\'三百一十五份\') == 1` 之后的下一句上。'
    '往后取管道数只认 `L[i].count(\'|\')` 现量，不照表头拄。',
    '',
    '这一轮两处常数仍是现量：`map.html` 行数 608 → 609（`wc -l` 计法），以 `<tr><td>` 开头的行 238 → 239、'
    '同一串当子串 362 → 363。',
    '',
    '十六页合计按现量相加：456,020 → 457,460。',
    '',
]
pc = PC.read_text()
assert pc.endswith('\n')
old_pc = len(pc.encode())
assert old_pc == 94741, old_pc
assert pc.count('456,020') == 1
assert pc.count('454,143') == 1
assert pc.count('450,533') == 1
assert pc.count('452,351') == 0
assert pc.count('这一轮的坑有四处') == 8
assert pc.rstrip('\n').endswith('同一串当子串 361 → 362。')
new_pc = pc.rstrip('\n') + '\n\n' + '\n'.join(SEC7)
assert new_pc.endswith('\n')
print('publish-checks', old_pc, '->', len(new_pc.encode()), 'seg', len('\n'.join(SEC7).encode()))

# ---------- shortlink-inventory.md ----------
SI = ROOT / 'docs/shortlink-inventory.md'
si = SI.read_text()
assert si.endswith('\n')
old_si = len(si.encode())
assert old_si == 62534, old_si
M = si.split('\n')
assert M[2].startswith('时点：Round 351（2027-01-01）。')
assert si.count('456,020') == 2
assert si.count('452,351') == 1
M[2] = M[2].replace('时点：Round 351（2027-01-01）。', '时点：Round 352（2027-01-01）。').replace('456,020', '457,460')
for idx, old, new in ((10, '135,626', '136,669'), (13, '22,089', '22,095'), (15, '60,371', '60,762')):
    assert M[idx].count(old) == 1, idx
    M[idx] = M[idx].replace(old, new)
SEG = (
    'Round 352 三页再长 1,440 字节：`map.html` 接上第 351 行（新行 974 字节、连换行 975，'
    '两段表后句各续一句并推到 351 与 350，合 68），到 136,669；`now.html` 四张卡换 351–348、'
    '新卡 563 挤掉 347 那行的 551，台账句净短 6，到 22,095；`index.html` 的 `Latest` 补 R351 一段 391 字节，'
    '到 60,762。十六页合计 456,020 → 457,460。图床短链没有新增也没有失效，'
    '全站仍是二百六十七处、逐页相加二百三十二、去重一百七十一，'
    '既有外链皆为三十天签名票据，到期需替换。'
)
body = '\n'.join(M[:-2]).rstrip('\n')
new_si = body + '\n\n' + SEG + '\n\n'
assert new_si.count('Round 352（2027-01-01）') == 1
assert new_si.count('457,460') == 2
assert new_si.count('456,020') == 2
assert new_si.endswith('\n')
print('shortlink-inventory', old_si, '->', len(new_si.encode()), 'seg', len(SEG.encode()))

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(new_pc)
SI.write_text(new_si)
