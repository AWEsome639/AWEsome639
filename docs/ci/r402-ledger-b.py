#!/usr/bin/env python3
"""Round 402 ledger payload B: reading-map.md, site-nav-audit.md, rounds/sums-audit.md to the Round 401 cross-section."""

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs/reading-map.md"
NA = ROOT / "docs/site-nav-audit.md"
SU = ROOT / "docs/rounds/sums-audit.md"
DRY = os.environ.get("DRY") == "1"

PC_NEW = "145,743"
INV_NEW = "81,062"

rm = RM.read_text()
na = NA.read_text()
su = SU.read_text()

rm_old, na_old, su_old = len(rm.encode()), len(na.encode()), len(su.encode())
assert rm_old == 122776, rm_old
assert na_old == 79118, na_old
assert su_old == 7475, su_old

RL = rm.split("\n")
assert RL[4].startswith("表里的字节数是 2027-01-02 当轮（Round 399）的 `wc -c` 实测值")
RL[4] = RL[4].replace("（Round 399）", "（Round 401）", 1)

assert RL[12].startswith("| 首页 | `index.html` | 77,477 | `543aaa7` |"), RL[12][:50]
RL[12] = RL[12].replace("77,477", "78,108", 1).replace("`543aaa7`", "`3c4f348`", 1)

assert RL[19].startswith("| Map | `map.html` | 165,661 | `543aaa7` |"), RL[19][:50]
RL[19] = RL[19].replace("165,661", "166,952", 1).replace("`543aaa7`", "`3c4f348`", 1)

assert RL[20].startswith("| Now | `now.html` | 21,732 | `543aaa7` |"), RL[20][:50]
RL[20] = RL[20].replace("21,732", "21,775", 1).replace("`543aaa7`", "`3c4f348`", 1)

assert RL[50] == "| 主索引 | 同仓 `docs/rounds/README.md` | 193,524 字节 | 一轮一行，表体止于第 395 行 |", repr(RL[50])
RL[50] = "| 主索引 | 同仓 `docs/rounds/README.md` | 194,536 字节 | 一轮一行，表体止于第 397 行 |"

assert RL[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 204,596 字节，表行二百四十六条"), RL[51][:60]
RL[51] = RL[51].replace("204,596 字节，表行二百四十六条", "206,573 字节，表行二百四十八条", 1)
assert RL[51].count("数据 153–395") == 1
RL[51] = RL[51].replace("数据 153–395", "数据 153–397", 1)

assert RL[52] == "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 394 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |", repr(RL[52])
RL[52] = "| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 396 行 | 按页反查：想知道某页被改过几次就看它，再往后看逐轮一文 |"

assert RL[54].count("（143,667 字节）") == 1
assert RL[54].count("（80,541 字节）") == 1
RL[54] = RL[54].replace("（143,667 字节）", "（%s 字节）" % PC_NEW, 1)
RL[54] = RL[54].replace("（80,541 字节）", "（%s 字节）" % INV_NEW, 1)

assert RL[512].startswith("Round 399 索引与站点各一笔（索引 `2850687`、站点 `543aaa7`）"), RL[512][:40]
assert RL[513] == "", repr(RL[513])
RM_TAIL = (
    "Round 401 索引与站点各一笔（索引 `731ca48`、站点 `3c4f348`）：补记页 204,596 → 206,573、"
    "主索引 193,524 → 194,536，表体止于第 397 行、表行二百四十八条，份数句到三百六十二份；"
    "站点三页到 166,952 / 21,775 / 78,108（三页合计 266,835，第一次过 266,000），十六页 504,769"
    "（第一次过 504,000）；五份台账推到上一轮截面，`publish-checks.md` 与 `shortlink-inventory.md` "
    "也就跟着长到 %s / %s 字节。" % (PC_NEW, INV_NEW)
)
rm_new = "\n".join(RL[:513] + [RM_TAIL] + RL[513:])

NAL = na.split("\n")
assert NAL[10] == "| `index.html` | 77,477 | 16 | — |", repr(NAL[10])
NAL[10] = "| `index.html` | 78,108 | 16 | — |"

assert NAL[17].startswith("| `map.html` | 165,661 | 12 | — （R273 补 271、272 两行"), NAL[17][:50]
NAL[17] = NAL[17].replace("`map.html` | 165,661 |", "`map.html` | 166,952 |", 1)
seg = "R399 补第 393 行（记 R397）与第 394 行（记 R398）） |"
assert NAL[17].endswith(seg), NAL[17][-50:]
NAL[17] = NAL[17][: -len(seg)] + (
    "R399 补第 393 行（记 R397）与第 394 行（记 R398），"
    "R401 补第 395 行（记 R399）与第 396 行（记 R400）） |"
)

assert NAL[20] == "| `now.html` | 21,732 | 11 | — （首页写作 `./`） |", repr(NAL[20])
NAL[20] = "| `now.html` | 21,775 | 11 | — （首页写作 `./`） |"

assert NAL[55].endswith("R399 复算 502,804（三页净涨 2,067：`map.html` 1,345、`now.html` 70、`index.html` 652）。"), NAL[55][-60:]
NAL[55] = NAL[55] + "R401 复算 504,769（三页净涨 1,965：`map.html` 1,291、`now.html` 43、`index.html` 631）。"

assert NAL[258].startswith("Round 399 索引与站点两笔（索引 `2850687`、站点 `543aaa7`）"), NAL[258][:40]
assert NAL[259] == "", repr(NAL[259])
NA_TAIL = (
    "Round 401 索引与站点两笔（索引 `731ca48`、站点 `3c4f348`）：`map.html` 接上第 395、396 两行"
    "（557 与 664 字节）到 166,952，表后那句的首句也从「表已排到第 394 行」修到「第 396 行」、"
    "链尾续 68 字节，`</table>` 随两行下移到第 574 行；`now.html` 四张卡换到 400–397，"
    "新两张 446 与 496、被挤掉的两张合计 899，整组 +43，台账句五处替换逐处等长、仍是 409 字节，"
    "整页 +43 到 21,775；`index.html` 的 `Latest` 段续 631 字节到 78,108，尾句与 href 一并推到 `round-400`；"
    "十六页合计 502,804 → 504,769，短链三列仍 267 / 232 / 171。"
)
na_new = "\n".join(NAL[:259] + [NA_TAIL] + NAL[259:])

SL = su.split("\n")
assert SL[77] == "| R399 | `543aaa7` | 77,477 | 165,661 | 21,732 | 502,804 | 502,804 | 0 |", repr(SL[77])
NEWROW = "| R401 | `3c4f348` | 78,108 | 166,952 | 21,775 | 504,769 | 504,769 | 0 |"
su_new = "\n".join(SL[:78] + [NEWROW] + SL[78:])

rm_out, na_out, su_out = len(rm_new.encode()), len(na_new.encode()), len(su_new.encode())

if DRY:
    print("rm_out", rm_out, rm_out - rm_old)
    print("na_out", na_out, na_out - na_old)
    print("su_out", su_out, su_out - su_old)
else:
    assert rm_out == 123274, rm_out
    assert na_out == 79937, na_out
    assert su_out == 7548, su_out
    RM.write_text(rm_new)
    NA.write_text(na_new)
    SU.write_text(su_new)
    print("wrote", rm_out, na_out, su_out)
