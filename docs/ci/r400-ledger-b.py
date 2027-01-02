import os
import sys

RM = "docs/reading-map.md"
NA = "docs/site-nav-audit.md"
SU = "docs/rounds/sums-audit.md"

PC_NEW = "143,667"
INV_NEW = "80,541"

RM_TAIL = "Round 399 索引与站点各一笔（索引 `2850687`、站点 `543aaa7`）：补记页 202,640 → 204,596、主索引 192,497 → 193,524，表体止于第 395 行、表行二百四十六条，份数句到三百六十份；站点三页到 165,661 / 21,732 / 77,477（三页合计第一次过 264,000），十六页 502,804；五份台账推到上一轮截面，`publish-checks.md` 与 `shortlink-inventory.md` 也就跟着长到 " + PC_NEW + " / " + INV_NEW + " 字节。"

NA_TAIL = "Round 399 索引与站点两笔（索引 `2850687`、站点 `543aaa7`）：`map.html` 接上第 393、394 两行（611 与 664 字节）到 165,661，表后那句的首句也从「表已排到第 392 行」修到「第 394 行」、链尾续 68 字节，`</table>` 随两行下移到第 572 行；`now.html` 四张卡换到 398–395，402 / 495 / 402 / 495 换成 445 / 516 / 402 / 495，前两张各厚 43 与 21 字节、台账句 403 → 409 只多两个汉字，整页 +70 到 21,732；`index.html` 的 `Latest` 段续 652 字节到 77,477，尾句与 href 一并推到 `round-398`；十六页合计 500,737 → 502,804，短链三列仍 267 / 232 / 171。"

SU_ROW = "| R399 | `543aaa7` | 77,477 | 165,661 | 21,732 | 502,804 | 502,804 | 0 |"

RM_PAIRS = [
    ("（Round 397）的 `wc -c` 实测值", "（Round 399）的 `wc -c` 实测值", 1),
    ("| 首页 | `index.html` | 76,825 | `ced4258` |", "| 首页 | `index.html` | 77,477 | `543aaa7` |", 1),
    ("| Map | `map.html` | 164,316 | `ced4258` |", "| Map | `map.html` | 165,661 | `543aaa7` |", 1),
    ("| Now | `now.html` | 21,662 | `ced4258` |", "| Now | `now.html` | 21,732 | `543aaa7` |", 1),
    ("| 192,497 字节 | 一轮一行，表体止于第 393 行 |", "| 193,524 字节 | 一轮一行，表体止于第 395 行 |", 1),
    ("| 202,640 字节，表行二百四十四条（含表头两行，数据 153–393，", "| 204,596 字节，表行二百四十六条（含表头两行，数据 153–395，", 1),
    ("| 表体止于第 392 行 | 按页反查", "| 表体止于第 394 行 | 按页反查", 1),
    ("`docs/publish-checks.md`（141,520 字节）", "`docs/publish-checks.md`（" + PC_NEW + " 字节）", 1),
    ("`docs/shortlink-inventory.md`（80,075 字节）", "`docs/shortlink-inventory.md`（" + INV_NEW + " 字节）", 1),
]

NA_PAIRS = [
    ("| `index.html` | 76,825 | 16 | — |", "| `index.html` | 77,477 | 16 | — |", 1),
    ("| `map.html` | 164,316 | 12 | — （", "| `map.html` | 165,661 | 12 | — （", 1),
    ("| `now.html` | 21,662 | 11 | — （首页写作 `./`） |", "| `now.html` | 21,732 | 11 | — （首页写作 `./`） |", 1),
    (
        "R397 补第 391 行（记 R395）与第 392 行（记 R396）） |",
        "R397 补第 391 行（记 R395）与第 392 行（记 R396），R399 补第 393 行（记 R397）与第 394 行（记 R398）） |",
        1,
    ),
    (
        "`index.html` 631）。",
        "`index.html` 631）。R399 复算 502,804（三页净涨 2,067：`map.html` 1,345、`now.html` 70、`index.html` 652）。",
        1,
    ),
]


def insert_after(text, prefix, new_para):
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, (prefix, idx)
    i = idx[0]
    assert lines[i + 1] == "", repr(lines[i + 1])
    lines = lines[: i + 1] + ["", new_para] + lines[i + 1 :]
    return "\n".join(lines)


def main():
    rm = open(RM, encoding="utf-8").read()
    na = open(NA, encoding="utf-8").read()
    su = open(SU, encoding="utf-8").read()

    rm_old, na_old, su_old = len(rm.encode()), len(na.encode()), len(su.encode())
    assert rm_old == 122317, rm_old
    assert na_old == 78291, na_old
    assert su_old == 7402, su_old
    assert rm.endswith("\n\n") and na.endswith("\n\n") and su.endswith("\n")

    rm_new = rm
    for old, new, n in RM_PAIRS:
        assert rm_new.count(old) == n, (old, rm_new.count(old))
        rm_new = rm_new.replace(old, new)
    rm_new = insert_after(rm_new, "Round 397 索引与站点各一笔", RM_TAIL)

    na_new = na
    for old, new, n in NA_PAIRS:
        assert na_new.count(old) == n, (old, na_new.count(old))
        na_new = na_new.replace(old, new)
    na_new = insert_after(na_new, "Round 397 索引与站点两笔", NA_TAIL)

    anchor = "| R397 | `ced4258` | 76,825 | 164,316 | 21,662 | 500,737 | 500,737 | 0 |"
    assert su.count(anchor) == 1
    su_new = su.replace(anchor, anchor + "\n" + SU_ROW)

    rm_n, na_n, su_n = len(rm_new.encode()), len(na_new.encode()), len(su_new.encode())
    print("rm", rm_old, "->", rm_n, rm_n - rm_old)
    print("na", na_old, "->", na_n, na_n - na_old)
    print("su", su_old, "->", su_n, su_n - su_old)

    if os.environ.get("DRY") == "1":
        open(RM, "w", encoding="utf-8").write(rm_new)
        open(NA, "w", encoding="utf-8").write(na_new)
        open(SU, "w", encoding="utf-8").write(su_new)
        print("DRY wrote three files")
        return

    assert rm_n == 122776, rm_n
    assert na_n == 79118, na_n
    assert su_n == 7475, su_n
    open(RM, "w", encoding="utf-8").write(rm_new)
    open(NA, "w", encoding="utf-8").write(na_new)
    open(SU, "w", encoding="utf-8").write(su_new)
    print("wrote", rm_n, na_n, su_n)


if __name__ == "__main__":
    sys.exit(main())
