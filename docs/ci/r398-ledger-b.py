import os
import sys

RM = "docs/reading-map.md"
NA = "docs/site-nav-audit.md"
SU = "docs/rounds/sums-audit.md"

PC_NEW = "141,520"
INV_NEW = "80,075"

RM_TAIL = "Round 397 索引与站点各一笔（索引 `c00283a`、站点 `ced4258`）：补记页 200,682 → 202,640、主索引 191,518 → 192,497，表体止于第 393 行、表行二百四十四条，份数句到三百五十八份；站点三页到 164,316 / 21,662 / 76,825（`now.html` 连续第二轮净减三字节，仍是份数句少一个汉字），十六页 500,737（首次越过五十万）；五份台账推到上一轮截面，`publish-checks.md` 与 `shortlink-inventory.md` 也就跟着长到 " + PC_NEW + " / " + INV_NEW + " 字节。"

NA_TAIL = "Round 397 索引与站点两笔（索引 `c00283a`、站点 `ced4258`）：`map.html` 接上第 391、392 两行（578 与 621 字节）到 164,316，表后那句的首句也从「表已排到第 390 行」修到「第 392 行」、链尾续 68 字节，`</table>` 随两行下移到第 570 行；`now.html` 四张卡换到 396–393，402 与 495 交替、与被挤掉的四张逐位等长，差异只落在台账句 406 → 403（「三百五十八」换「三百六十」少一个汉字），整页第二回净减到 21,662；`index.html` 的 `Latest` 段续 631 字节到 76,825，并将上一轮漏指的 `round-392.md` 订正到 `round-396.md`；十六页合计 498,840 → 500,737，短链三列仍 267 / 232 / 171。"

SU_ROW = "| R397 | `ced4258` | 76,825 | 164,316 | 21,662 | 500,737 | 500,737 | 0 |"

RM_PAIRS = [
    ("（Round 395）的 `wc -c` 实测值", "（Round 397）的 `wc -c` 实测值", 1),
    ("| 首页 | `index.html` | 76,194 | `6c37a38` |", "| 首页 | `index.html` | 76,825 | `ced4258` |", 1),
    ("| Map | `map.html` | 163,047 | `6c37a38` |", "| Map | `map.html` | 164,316 | `ced4258` |", 1),
    ("| Now | `now.html` | 21,665 | `6c37a38` |", "| Now | `now.html` | 21,662 | `ced4258` |", 1),
    ("| 191,518 字节 | 一轮一行，表体止于第 391 行 |", "| 192,497 字节 | 一轮一行，表体止于第 393 行 |", 1),
    ("| 200,682 字节，表行二百四十二条（含表头两行，数据 153–391，", "| 202,640 字节，表行二百四十四条（含表头两行，数据 153–393，", 1),
    ("| 表体止于第 390 行 | 按页反查", "| 表体止于第 392 行 | 按页反查", 1),
    ("`docs/publish-checks.md`（139,352 字节）", "`docs/publish-checks.md`（" + PC_NEW + " 字节）", 1),
    ("`docs/shortlink-inventory.md`（79,665 字节）", "`docs/shortlink-inventory.md`（" + INV_NEW + " 字节）", 1),
]

NA_PAIRS = [
    ("| `index.html` | 76,194 | 16 | — |", "| `index.html` | 76,825 | 16 | — |", 1),
    ("| `map.html` | 163,047 | 12 | — （", "| `map.html` | 164,316 | 12 | — （", 1),
    ("| `now.html` | 21,665 | 11 | — （首页写作 `./`） |", "| `now.html` | 21,662 | 11 | — （首页写作 `./`） |", 1),
    (
        "R395 补第 389 行（记 R393）与第 390 行（记 R394）） |",
        "R395 补第 389 行（记 R393）与第 390 行（记 R394），R397 补第 391 行（记 R395）与第 392 行（记 R396）） |",
        1,
    ),
    (
        "`index.html` 613）。",
        "`index.html` 613）。R397 复算 500,737（三页净涨 1,897：`map.html` 1,269、`now.html` −3、`index.html` 631）。",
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
    assert rm_old == 121786, rm_old
    assert na_old == 77399, na_old
    assert su_old == 7329, su_old
    assert rm.endswith("\n\n") and na.endswith("\n\n") and su.endswith("\n")

    rm_new = rm
    for old, new, n in RM_PAIRS:
        assert rm_new.count(old) == n, (old, rm_new.count(old))
        rm_new = rm_new.replace(old, new)
    rm_new = insert_after(rm_new, "Round 395 索引与站点各一笔", RM_TAIL)

    na_new = na
    for old, new, n in NA_PAIRS:
        assert na_new.count(old) == n, (old, na_new.count(old))
        na_new = na_new.replace(old, new)
    na_new = insert_after(na_new, "Round 395 索引与站点两笔", NA_TAIL)

    anchor = "| R395 | `6c37a38` | 76,194 | 163,047 | 21,665 | 498,840 | 498,840 | 0 |"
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

    assert rm_n == 122317, rm_n
    assert na_n == 78291, na_n
    assert su_n == 7402, su_n
    open(RM, "w", encoding="utf-8").write(rm_new)
    open(NA, "w", encoding="utf-8").write(na_new)
    open(SU, "w", encoding="utf-8").write(su_new)
    print("wrote", rm_n, na_n, su_n)


if __name__ == "__main__":
    sys.exit(main())
