import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def wr(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:40], s.count(a))
    return s.replace(a, b, n)

P1 = "这一轮把「干跑到底能不能当数」分成了两种情况。同一份载荷，若只是搬运已有的行文、一字未改，干跑量到的字节与落地全等：索引两页干跑得 87,839 与 104,658，落地后再量仍是 87,839 与 104,658。若压缩时改动了句子，干跑就只作逻辑校验——上一轮那 86,396 / 104,027 / 81,005 三个预测全落空，正是这一条。判据不在跑没跑，而在行文改没改。"
P2 = "锚串不要按 `repr()` 抄。首页 `Latest` 末句的锚，从 `repr()` 里读出来会多带一个单引号，照抄必不中；正文里本没有那个引号。抄锚一律从 `grep` 的原文取，写进载荷前先 `count` 一遍确认唯一。"
P3 = "页也不必逐轮变长。`now.html` 这一轮换「最近四轮」的四张卡，删去的第 293 张比新补的第 297 张长，页从 22,067 落到 21,952。台账里的「改前 → 改后」照实记负数，不为好看去补字。"

p = "docs/publish-checks.md"
s = rd(p)
s = rep(s, "量一遂再写，不要沿用印象。", "量一遍再写，不要沿用印象。")
s = s.rstrip("\n") + "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
wr(p, s)

p = "docs/shortlink-inventory.md"
s = rd(p)
s = rep(s, "时点：Round 297（2027-01-01）。", "时点：Round 298（2027-01-01）。")
s = rep(s, "页面合计 369,319 字节。", "页面合计 370,503 字节。")
s = rep(s, "| `map.html` | 80,959 | 24 | 22 |", "| `map.html` | 81,837 | 24 | 22 |")
s = rep(s, "| `now.html` | 22,067 | 26 | 24 |", "| `now.html` | 21,952 | 26 | 24 |")
s = rep(s, "| `index.html` | 28,359 | 19 | 18 |", "| `index.html` | 28,780 | 19 | 18 |")
BUL = "- Round 298 换数到 R298 截面：`map.html` 接上第 297 行、表后句改到第 297 行并注明这一行是 R298 补的、到 81,837（长 878 字节）；`now.html` 的四张卡从 293–296 换到 294–297，台账句推到 `round-297.md` / 二百六十二份 / 一百四十八行 / 87,839 字节、到 21,952（短 115 字节，删去的那张卡比新卡长）；`index.html` 的 `Latest` 补 R297 一段、末句改指 `round-297`、到 28,780（长 421 字节）；三页合计 369,319 → 370,503（+1,184），短链一处未增，仍是二百六十七处、逐页相加 232、去重 171。"
s = s.rstrip("\n") + "\n" + BUL + "\n"
wr(p, s)

subprocess.check_call(["git", "add", "docs/publish-checks.md", "docs/shortlink-inventory.md"])
subprocess.check_call(["git", "commit", "-m", "docs: ledgers A to round 298"])
subprocess.check_call(["git", "push", "origin", "main"])
