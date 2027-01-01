import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

def sizes(p):
    return len(p.read_bytes())

PC = ROOT / 'docs/publish-checks.md'
SL = ROOT / 'docs/shortlink-inventory.md'

pc_before = sizes(PC)
pc = PC.read_text()

SEG_PC = '''### Round 360

站点三页先落地：`map.html` 144,296 → 145,458（第 359 行 1,093 字节、连换行 1,094，两段表后句各续 34 合 68），`now.html` 21,809 → 21,809（新卡 485，挤掉的第 355 张也是 485，台账句 406 字节等长换数，净 0），`index.html` 65,134 → 65,925（`Latest` 续 R359 段 791 字节、末行改指 `round-359`）；三页合计 231,239 → 233,192。

索引两页随后：补记页 168,386 → 169,656（新行 1,269 字节，插在第 358 行之后、表后订正条之前），主索引 175,021 → 176,277（份数句「三百二十三份」改「三百二十四份」，同行末续 R359 段 821 字节，表体插第 359 行 434 字节）。两份索引都只加不改。

这一轮的坑在通道上，不在内容上，值得单独记：`r360` 那两支 runner 的 `paths` 写成了载荷路径（`docs/ci/r360-index.yml`、`ci/r360-site.yml`），而 runner 自身住在 `.github/workflows/` 下，两个路径永远碰不上，Actions 一次都没有运行；等过八十秒、七十五秒、八十五秒三次现量，两仓字节一格没动。Round 361 首将它改成 runner 自身路径，两仓数据笔逐笔落地：`f7a64c1` 与 `6a3eaaf`。教训一句：**`paths` 要写触发它的那个文件自身的路径，不是它要改的文件。**

结构数照旧现量：`map.html` 行数 617 → 618、行首 `<tr><td>` 246 → 247、子串 370 → 371，`<table` 与 `</table>` 仍各四处；`now.html` 卡片仍是四张，序为 359–356；十六页的页面数、短链处数与唯一值这一轮一个没动。

十六页合计按现量相加：469,173 → 471,126。'''

assert pc.count('### Round 360') == 0, 'pc already has r360'
pc_new = pc.rstrip('\n') + '\n\n' + SEG_PC + '\n'
assert pc_new.count('471,126') == 1, pc_new.count('471,126')

sl_before = sizes(SL)
sl = SL.read_text()

assert sl.count('时点：Round 359（2027-01-01）。') == 1
assert sl.count('页面合计 469,173 字节') == 1
sl_new = sl.replace('时点：Round 359（2027-01-01）。', '时点：Round 360（2027-01-01）。', 1)
sl_new = sl_new.replace('页面合计 469,173 字节', '页面合计 471,126 字节', 1)

for old, new in [('| `map.html` | 144,296 | 24 | 22 |', '| `map.html` | 145,458 | 24 | 22 |'),
                 ('| `index.html` | 65,134 | 19 | 18 |', '| `index.html` | 65,925 | 19 | 18 |')]:
    assert sl_new.count(old) == 1, (old, sl_new.count(old))
    sl_new = sl_new.replace(old, new, 1)

SEG_SL = ('Round 360 三页再长 1,953 字节：`map.html` 接上第 359 行（新行 1,093 字节、连换行 1,094，'
          '两段表后句各续 34 合 68），到 145,458；`now.html` 四卡换 359–356（新卡 485 字节，'
          '挤掉的第 355 张也是 485，台账句等长换数仍在 406 字节），净 0，到 21,809；'
          '`index.html` 的 `Latest` 续 R359 段 791 字节、末行改指 `round-359`，到 65,925。'
          '三页合计 231,239 → 233,192，十六页 469,173 → 471,126。图床短链这一轮无增减，'
          '仍二百六十七处、逐页相加二百三十二、去重一百七十一个；'
          '页面里的外链皆为三十天签名票据，到期需替换。')

L = sl_new.split('\n')
assert L[-1] == '' and L[-2] == '' and L[-3] != '' and 'Round 359 三页再长' in L[-3], [repr(x)[:24] for x in L[-4:]]
out = '\n'.join(L[:-2]).rstrip('\n') + '\n\n' + SEG_SL + '\n\n'
assert out.count('471,126') == 2, out.count('471,126')

PC.write_text(pc_new)
SL.write_text(out)

print('publish-checks', pc_before, '->', sizes(PC), 'delta', sizes(PC) - pc_before)
print('shortlink     ', sl_before, '->', sizes(SL), 'delta', sizes(SL) - sl_before)
print('pc seg', len(SEG_PC.encode()), 'sl seg', len(SEG_SL.encode()))

if os.environ.get('DRY'):
    sys.exit(0)
