import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

SEG = '\n\n'.join([
    '### Round 359',
    '站点三页先落地：`map.html` 143,163 → 144,296（第 358 行 1,064 字节、连换行 1,065，两段表后句各续 34 合 68），'
    '`now.html` 21,862 → 21,809（新卡 485，挤掉的第 354 张是 538，台账句 406 字节等长换数），'
    '`index.html` 64,365 → 65,134（`Latest` 续 R358 段 769 字节，末行仍 133 字节、只将「第 356 轮」改「第 357 轮」'
    '与 `round-357` 改 `round-358`）；三页合计 229,390 → 231,239。',
    '索引两页随后：补记页 167,243 → 168,386（新行 1,142 字节，插在第 357 行之后、表后订正条之前），'
    '主索引 173,688 → 175,021（份数句「三百二十二份」改「三百二十三份」，同行末续 R358 段 898 字节，'
    '表体插第 358 行 434 字节）。两份索引都只加不改：表行与叙述段都写上一轮的整条链，旧字一律不删。',
    '这一轮两处坑都在通道上，不在内容上：索引载荷与站点载荷推上去后各与本机 `cmp` 差三行注释'
    '（落库版漏抄 print 前的分段注释），行为等价——拿落库版本跑 `DRY=1`，得同一组 168,386 / 175,021'
    '与 144,296 / 21,809 / 65,134，与本地稿一致，故按落库版本落地。',
    '结构数照旧现量：`map.html` 行数 616 → 617、行首 `<tr><td>` 245 → 246、子串 369 → 370，'
    '`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 358–355；'
    '十六页的页面数、短链处数与唯一值这一轮一个没动。',
    '十六页合计按现量相加：467,324 → 469,173。',
])

s = PC.read_text()
b0 = len(s.encode())
assert b0 == 105657, b0
assert s.endswith('\n')
assert s.count('### Round 358') == 1
assert s.count('### Round 359') == 0
out = s.rstrip('\n') + '\n\n' + SEG + '\n'
b1 = len(out.encode())
print('publish-checks', b0, '->', b1, 'seg', len(SEG.encode()))
assert out.count('### Round 359') == 1
assert out.count('467,324') == 2
assert out.count('469,173') == 1
assert out.count('231,239') == 1

t = SL.read_text()
c0 = len(t.encode())
assert c0 == 66436, c0
M = t.split('\n')
assert len(M) == 242
assert M[2].count('Round 358') == 1 and M[2].count('467,324') == 1
M[2] = M[2].replace('Round 358', 'Round 359').replace('467,324', '469,173')
assert M[10] == '| `map.html` | 143,163 | 24 | 22 |', M[10]
assert M[13] == '| `now.html` | 21,862 | 26 | 24 |', M[13]
assert M[15] == '| `index.html` | 64,365 | 19 | 18 |', M[15]
M[10] = M[10].replace('143,163', '144,296')
M[13] = M[13].replace('21,862', '21,809')
M[15] = M[15].replace('64,365', '65,134')

NEW = (
    'Round 359 三页再长 1,849 字节：`map.html` 接上第 358 行（新行 1,064 字节、连换行 1,065），'
    '两段表后句各续 34 合 68，到 144,296；`now.html` 四卡换 358–355（新卡 485 字节，挤掉的第 354 张是 538，'
    '台账句等长换数仍在 406 字节），净短 53，到 21,809；`index.html` 的 `Latest` 续 R358 段 769 字节、'
    '末行改指 `round-358`，到 65,134。三页合计 229,390 → 231,239，十六页 467,324 → 469,173。'
    '图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、去重一百七十一个；'
    '页面里的外链皆为三十天签名票据，到期需替换。'
)
out2 = '\n'.join(M[:-2]).rstrip('\n') + '\n\n' + NEW + '\n\n'
c1 = len(out2.encode())
print('shortlink', c0, '->', c1, 'seg', len(NEW.encode()))
assert out2.count('467,324') == 2
assert out2.count('229,390') == 2
assert out2.count('469,173') == 2
assert out2.count('231,239') == 1

if os.environ.get('DRY'):
    sys.exit(0)

PC.write_text(out)
SL.write_text(out2)
