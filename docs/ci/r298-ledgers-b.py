import io, subprocess

def rd(p):
    return io.open(p, encoding="utf-8").read()

def wr(p, s):
    io.open(p, "w", encoding="utf-8", newline="").write(s)

def rep(s, a, b, n=1):
    assert s.count(a) == n, "anchor %r count=%d" % (a[:44], s.count(a))
    return s.replace(a, b, n)

p = "docs/reading-map.md"
s = rd(p)
s = rep(s, "当轮（Round 297）的 `wc -c` 实测值", "当轮（Round 298）的 `wc -c` 实测值")
s = rep(s, "| 首页 | `index.html` | 28,359 | `3e4eebc` |", "| 首页 | `index.html` | 28,780 | `d0f200b` |")
s = rep(s, "| Map | `map.html` | 80,959 | `3e4eebc` |", "| Map | `map.html` | 81,837 | `d0f200b` |")
s = rep(s, "| Now | `now.html` | 22,067 | `33dcbe4` |", "| Now | `now.html` | 21,952 | `d0f200b` |")
s = rep(s, "| 104,031 字节 | 一轮一行，表体止于第 296 行 |", "| 104,658 字节 | 一轮一行，表体止于第 297 行 |")
s = rep(s, "| 86,390 字节，表行一百四十七条（含表头两行，数据 153–296，",
        "| 87,839 字节，表行一百四十八条（含表头两行，数据 153–297，")
R = "Round 298 接着往下收：主页索引两页接上第 297 行、到 87,839 与 104,658（`a101978`），站点三页一比到 81,837 / 21,952 / 28,780（`d0f200b`）——`now.html` 短了 115 字节，删去的第 293 张卡比新补的第 297 张长；四份描述型台账分两支收到十六页合计 369,319 → 370,503，其中核对单 32,803 → 33,751、短链总账 29,387 → 29,994（`9e21c99`）。这一轮另将核对单末尾一处「量一遂」订正成「量一遍」。"
s = s.rstrip("\n") + "\n" + R + "\n"
wr(p, s)

p = "docs/site-nav-audit.md"
s = rd(p)
s = rep(s, "| `index.html` | 28,359 | 16 | — |", "| `index.html` | 28,780 | 16 | — |")
s = rep(s, "| `map.html` | 80,959 | 12 | — （", "| `map.html` | 81,837 | 12 | — （")
s = rep(s, "R297 补第 296 行） |", "R297 补第 296 行，R298 补第 297 行） |")
s = rep(s, "| `now.html` | 22,067 | 11 | — （首页写作 `./`） |", "| `now.html` | 21,952 | 11 | — （首页写作 `./`） |")
s = rep(s, "R297 复算 369,319。", "R297 复算 369,319，R298 复算 370,503。")
B = "- R298（2027-01-01）：`map.html` 轮次表接上第 297 行、到 81,837，`now.html` 的四张卡换到 294–297、到 21,952（删掉的第 293 张比新卡长，页反而短了 115 字节），`index.html` 的 `Latest` 补 R297 一段、末句改指 `round-297`、到 28,780（三页同笔 `d0f200b`）；本表十六行的字节跟着换，nav 条数与缺口一栏未动，十六页合计到 370,503。"
s = s.rstrip("\n") + "\n" + B + "\n"
wr(p, s)

subprocess.check_call(["git", "add", "docs/reading-map.md", "docs/site-nav-audit.md"])
subprocess.check_call(["git", "commit", "-m", "docs: ledgers B to round 298"])
subprocess.check_call(["git", "push", "origin", "main"])
