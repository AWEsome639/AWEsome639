import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PC = ROOT / "docs/publish-checks.md"
SL = ROOT / "docs/shortlink-inventory.md"

# ---------- publish-checks.md ----------
PT = PC.read_text()
assert PT.rstrip("\n").endswith("眼睛多数不准。"), repr(PT[-20:])
SEG = ("\n\n**补一行之前，先把上一行读全。** Round 318 开手时才发现主索引的表末行是残的："
       "第 316 行停在「份数句到二百八十份（`914424f`）；」就断了，没有 `|` 收尾，"
       "是上一轮将这张长表当锚替换时只写进了前半句。这一轮顺带补齐，并在行尾补上一句教训。"
       "凡「往后接一行」的活，先看上一行是否合语法（该以 `|` 收尾的有没有收），"
       "不齐的顺手补，再插新行；只按内容 replace 而不管结构，残页会一轮一轮留下去。\n\n"
       "**干跑打印不当字节账。** 同一轮台账 B 的干跑打出 `site-nav-audit 33716 -> 34499`，"
       "看着像本机稿比远端多出 44 字节；那 44 字节其实是载荷前面两次替换自己加进去的，"
       "`print(len(...))` 打印的是已经重绑过的变量。判真值只认 `git cat-file -s FETCH_HEAD:<path>`。"
       "这一条与 R302 记的重了，说明手会自己回去——所以核对单留两遍。\n")
new_pt = PT.rstrip("\n") + SEG
assert new_pt.count("补一行之前，先把上一行读全") == 1
assert new_pt.count("干跑打印不当字节账") == 1
assert new_pt.endswith("\n")

# ---------- shortlink-inventory.md ----------
ST = SL.read_text()
S = ST.split("\n")
L3 = S[2]
assert L3.startswith("时点：Round 317（2027-01-01）。"), L3[:40]
assert L3.count("396,898") == 1 and L3.count("二百六十七处") == 1
l3 = (L3.replace("Round 317（2027-01-01）", "Round 318（2027-01-01）", 1)
        .replace("396,898 字节", "400,278 字节", 1))
assert l3.count("Round 318") == 1
S[2] = l3

assert S[10] == "| `map.html` | 98,998 | 24 | 22 |", repr(S[10])
S[10] = "| `map.html` | 101,779 | 24 | 22 |"
assert S[13] == "| `now.html` | 21,866 | 26 | 24 |", repr(S[13])
S[13] = "| `now.html` | 21,860 | 26 | 24 |"
assert S[15] == "| `index.html` | 38,100 | 19 | 18 |", repr(S[15])
S[15] = "| `index.html` | 38,705 | 19 | 18 |"

BULLET = ("- Round 318 换数到 R318：`map.html` 接上第 317 行、表后句改到第 317 行并注明这一行是 R318 补的、"
          "到 101,779（长 2,781 字节）；`now.html` 的四张卡从 312–315 换到 313–316，新卡 473 字节、"
          "挤掉的 313 那行 512，两下相减短 39 字节，台账句里「二百八十一→二百八十二」「一百六十七→一百六十八」"
          "各多一字、「十一万四千零一→十一万五千四百三十九」多五字节、「第 316→317」不动，相抵净短 6 字节，"
          "全页短 6 字节；`index.html` 的 `Latest` 补 R317 一段、末句改指 `round-317`、到 38,705（长 605）。"
          "三页合计 396,898 → 400,278（+3,380）。短链仍二百六十七处，这一轮一张未增。")
body = "\n".join(S)
assert body.rstrip("\n").endswith("三页合计 395,680 → 396,898（+1,218）。短链仍二百六十七处，这一轮一张未增。"), repr(body[-40:])
new_st = body.rstrip("\n") + "\n" + BULLET + "\n"
assert new_st.count("400,278") == 2, new_st.count("400,278")
assert new_st.count("101,779") == 2, new_st.count("101,779")
assert new_st.count("38,705") == 2, new_st.count("38,705")

if os.environ.get("DRY"):
    print("publish-checks", len(PT.encode()), "->", len(new_pt.encode()))
    print("shortlink-inventory", len(ST.encode()), "->", len(new_st.encode()))
    sys.exit(0)

PC.write_text(new_pt)
SL.write_text(new_st)
print("publish-checks", len(new_pt.encode()))
print("shortlink-inventory", len(new_st.encode()))
