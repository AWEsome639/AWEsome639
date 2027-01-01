import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs/reading-map.md"
NA = ROOT / "docs/site-nav-audit.md"

# ---------- reading-map.md ----------
RT = RM.read_text()
R = RT.split("\n")
assert len(R) == 304, len(R)
assert R[4].startswith("表里的字节数是 2027-01-01 当轮（Round 317）"), R[4][:50]
r4 = R[4].replace("（Round 317）", "（Round 318）", 1)
assert r4.count("Round 318") == 1, r4.count("Round 318")
R[4] = r4

assert R[12] == "| 首页 | `index.html` | 38,100 | `eed9376` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |", repr(R[12][:40])
R[12] = R[12].replace("| 38,100 | `eed9376` |", "| 38,705 | `12652b0` |", 1)
assert R[19].startswith("| Map | `map.html` | 98,998 | `eed9376` |"), R[19][:50]
R[19] = R[19].replace("| 98,998 | `eed9376` |", "| 101,779 | `12652b0` |", 1)
assert R[20].startswith("| Now | `now.html` | 21,866 | `eed9376` |"), R[20][:50]
R[20] = R[20].replace("| 21,866 | `eed9376` |", "| 21,860 | `12652b0` |", 1)

assert R[50].startswith("| 主索引 | 同仓 `docs/rounds/README.md` | 124,009 字节 | 一轮一行，表体止于第 316 行 |"), R[50][:60]
R[50] = ("| 主索引 | 同仓 `docs/rounds/README.md` | 125,895 字节 | 一轮一行，表体止于第 317 行 |")
assert R[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 114,001 字节，表行一百六十七条（含表头两行，数据 153–316，"), R[51][:70]
R[51] = R[51].replace("114,001 字节", "115,439 字节", 1).replace("一百六十七条", "一百六十八条", 1).replace("153–316", "153–317", 1)
assert R[52] == "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 316 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |", repr(R[52][:40])
R[52] = R[52].replace("表体止于第 316 行", "表体止于第 317 行", 1)

A_SH = "b78b21c"
I_SH = "eb5ef52"
S_SH = "12652b0"
P1 = ("四份描述型台账这一轮收口到 400,278：核对单 51,387 → 52,352、短链总账 41,002 → 41,744（`" + A_SH + "`）、"
      "本页与导航审计随之换数。这一轮动手前先补齐了主索引里被截断的第 316 行 —— 那张长表上一轮只写进了前半句。")
P2 = ("索引两页也在这一轮接上第 317 行：补记页 114,001 → 115,439、主索引 124,009 → 125,895（`" + I_SH + "`）；"
      "站点三页 98,998 → 101,779 / 21,866 → 21,860 / 38,100 → 38,705（`" + S_SH + "`），十六页合计停在 400,278。"
      "两条新行写的都是 R317 那一轮的账：五笔数据、两仓、四张台账加一份建档。")
body = "\n".join(R)
assert body.endswith("两条新行写的都是 R316 那一轮的账：五笔数据、两仓、四张台账加一份建档。\n"), repr(body[-40:])
new_rt = body.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n"
assert new_rt.count("400,278") == 2, new_rt.count("400,278")

# ---------- site-nav-audit.md ----------
NT = NA.read_text()
N = NT.split("\n")
assert N[10] == "| `index.html` | 38,100 | 16 | — |", repr(N[10])
N[10] = "| `index.html` | 38,705 | 16 | — |"
assert N[17].startswith("| `map.html` | 98,998 | 12 |"), N[17][:40]
n17 = N[17]
assert n17.count("R317 补第 316 行） |") == 1, n17[-40:]
n17 = n17.replace("| 98,998 | 12 |", "| 101,779 | 12 |", 1).replace("R317 补第 316 行） |", "R317 补第 316 行，R318 补第 317 行） |", 1)
N[17] = n17
assert N[20] == "| `now.html` | 21,866 | 11 | — （首页写作 `./`） |", repr(N[20])
N[20] = "| `now.html` | 21,860 | 11 | — （首页写作 `./`） |"

assert N[55].endswith("R316 复算 395,680。R317 复算 396,898。"), N[55][-40:]
N[55] = N[55] + "R318 复算 400,278。"

BUL = ("- R318（2027-01-01）：`map.html` 轮次表接上第 317 行、到 101,779（长 2,781 字节，比前几轮大得多——"
       "新行里多写了「补齐主索引残行」这一句）；`now.html` 四张卡 313–316 换到 314–317、到 21,860（短 6 字节——"
       "新卡 473、挤掉的 313 那行 512，相减短 39 字节，台账句里「二百八十一→二百八十二」与「一百六十七→一百六十八」"
       "各多一字、「十一万四千零一→十一万五千四百三十九」多五字节，相抵净短 6 字节），"
       "台账句同时换到 `round-317.md` / 二百八十二份 / 一百六十八条 / 115,439 字节、第 317 行；"
       "`index.html` 的 `Latest` 补 R317 一段、到 38,705（长 605 字节），末句改指 `round-317`；"
       "三页合计 396,898 → 400,278。这一轮先补了主索引里被截断的第 316 行 —— 补新行之前先把上一行读全。")
body2 = "\n".join(N)
assert body2.endswith("这一轮 now 与首页两支又栽在 `assert` 上：缩进多抄了一个空格，行内 `315` 数成两处、实际三处。\n"), repr(body2[-40:])
new_nt = body2.rstrip("\n") + "\n" + BUL + "\n"
assert new_nt.count("400,278") == 2, new_nt.count("400,278")
assert new_nt.count("101,779") == 2, new_nt.count("101,779")
assert new_nt.count("38,705") == 2, new_nt.count("38,705")

if os.environ.get("DRY"):
    print("reading-map", len(RT.encode()), "->", len(new_rt.encode()))
    print("site-nav-audit", len(NT.encode()), "->", len(new_nt.encode()))
    sys.exit(0)

RM.write_text(new_rt)
NA.write_text(new_nt)
print("reading-map", len(new_rt.encode()))
print("site-nav-audit", len(new_nt.encode()))
