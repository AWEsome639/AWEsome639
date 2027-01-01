import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

# ---------- publish-checks.md ----------
s = PC.read_text(encoding='utf-8')
assert s.count('### Round 362') == 1, s.count('### Round 362')
assert s.count('十六页合计按现量相加：471,126 → 472,816。') == 1
assert s.count('### Round 363') == 0
assert s.count('### Round 364') == 0

SEG_PC = (
    '### Round 363\n'
    '\n'
    '台账三样一次补齐，一支 runner 收五文件（两份载荷 `c571c76` 与 `4458832`、runner `9fcca90`、数据笔 `5451570`、建档 `6414c3d`）：'
    '本页接上 `### Round 361` 与 `### Round 362` 两段，到 110,463；短链总账到 68,352、阅读地图到 110,802、导航审计到 64,677、'
    '对账页到 6,088，两条 `cmp` 全等。站点三页这一轮未动，仍 146,677 / 21,930 / 66,275（三页 234,882、十六页 472,816）。'
    '新拼法记在这里：两份载荷先各自推上，只推一支 runner 顺序跑两个脚本、五文件一次 `add` 一次 `push`，'
    '避开两支 runner 同分支 push 的非快进竞争。\n'
    '\n'
    '### Round 364\n'
    '\n'
    '索引两页 `2be6dbb`（载荷 `bf0a053`、runner `41d1939`）：补记页 171,103 → 172,263（第 361 行 1,160 字节，'
    '表行二百零八 → 二百零九条），主索引 176,712 → 177,128（表体第 361 行 444 字节、份数句到「Round 36 到 Round 360，共三百二十六份」）。\n'
    '\n'
    '站点三页 `7f5378b`（载荷 `7f3ba21`、runner `d11a023`）：`map.html` 146,677 → 147,429（第 361 行 683 字节、连换行 684，'
    '两段表后句各续 34 字节并一起推到 361 与 360），`now.html` 21,930 → 21,967（新卡 520 换掉 `round-357` 那张 486，'
    '四卡 363–358，台账句 403 → 406），`index.html` 66,275 → 66,636（`Latest` 段 48,652 → 49,013，续 R363 一段 361 字节）。'
    '三页合计 234,882 → 236,032。建档 `4e83a4d` 3,394。\n'
    '\n'
    '结构数照旧现量：`map.html` 行首 `<tr><td>` 248 → 249，`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，'
    '序为 363–358；十六页的页面数与短链处数这一轮一个没动。\n'
    '\n'
    '十六页合计按现量相加：472,816 → 473,966。\n'
)
PC.write_text(s.rstrip('\n') + '\n\n' + SEG_PC, encoding='utf-8')

# ---------- shortlink-inventory.md ----------
L = SL.read_text(encoding='utf-8').split('\n')
assert L[-1] == '' and L[-2] == '', (L[-1], L[-2])
s0 = '\n'.join(L)
assert s0.count('时点：Round 361（2027-01-01）') == 1
assert s0.count('472,816') == 3, s0.count('472,816')
assert s0.count('| `map.html` | 146,677 | 24 | 22 |') == 1
assert s0.count('| `now.html` | 21,930 | 26 | 24 |') == 1
assert s0.count('| `index.html` | 66,275 | 19 | 18 |') == 1

s1 = s0.replace('时点：Round 361（2027-01-01）', '时点：Round 364（2027-01-02）')
s1 = s1.replace('页面合计 472,816 字节', '页面合计 473,966 字节')
s1 = s1.replace('| `map.html` | 146,677 | 24 | 22 |', '| `map.html` | 147,429 | 24 | 22 |')
s1 = s1.replace('| `now.html` | 21,930 | 26 | 24 |', '| `now.html` | 21,967 | 26 | 24 |')
s1 = s1.replace('| `index.html` | 66,275 | 19 | 18 |', '| `index.html` | 66,636 | 19 | 18 |')

SEG_SL = (
    'Round 363 与 Round 364 两笔落地后合到 473,966：Round 363 只补台账，站点正文一个字节没动；'
    'Round 364 的 `map.html` 接上第 361 行（683 字节、连换行 684，两段表后句各续 34），到 147,429；'
    '`now.html` 四卡从 362–359 换到 363–358（新卡 520 换掉 `round-357` 那张 486，台账句 403 → 406），到 21,967；'
    '`index.html` 的 `Latest` 续 R363 一段 361 字节，到 66,636。三页合计 234,882 → 236,032，十六页 472,816 → 473,966。'
    '图床短链这一轮无增减，仍二百六十七处、逐页相加二百三十二、去重一百七十一个；'
    '页面里的外链皆为三十天签名票据，到期需替换。'
)
s2 = s1.rstrip('\n') + '\n\n' + SEG_SL + '\n\n'
SL.write_text(s2, encoding='utf-8')

print('publish-checks', len(s.encode()), '->', len(PC.read_text(encoding='utf-8').encode()))
print('shortlink', len(s0.encode()), '->', len(SL.read_text(encoding='utf-8').encode()))

if os.environ.get('DRY'):
    sys.exit(0)
