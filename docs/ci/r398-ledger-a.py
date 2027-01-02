import os
import sys

PC = "docs/publish-checks.md"
INV = "docs/shortlink-inventory.md"

CHAPTER = """### Round 397

索引两页 `c00283a`（载荷 `a4a05ff`：`docs/ci/r397-index.py` 与 runner 同笔提交，`paths` 指 runner 自身路径，一笔即触发）：补记页 200,682 → 202,640（第 392 行 990 字节、第 393 行 966 字节，各连换行 991 与 967，表体数据行二百三十九 → 二百四十一条），主索引 191,518 → 192,497（表体第 392 行 531 字节、第 393 行 446 字节，份数句「Round 36 到 Round 390，共三百五十六份」→「Round 36 到 Round 392，共三百五十八份」）。补的是 R395 与 R396 两行：前者索引与站点双笔、后者只动台账，站点一侧的字节在 R396 一行里是平的，所以第 393 行的文字比第 392 行短。

站点三页 `ced4258`（载荷 `f1b13f4`：`ci/r397-site.py` 与 runner）：`map.html` 163,047 → 164,316（第 391 行 578 字节、第 392 行 621 字节，各连换行 579 与 622，两行插在 `</table>` 之前、标签随两行下移到第 570 行；表后那句的首句从「表已排到第 390 行」改到「第 392 行」，链尾续「第 391 行是 Round 395 补的，第 392 行是 Round 396 补的，」共 68 字节，那一句 4,446 → 4,514），`now.html` 21,665 → 21,662（四张卡换到 396–393，402 与 495 交替、与被挤掉的四张逐位等长，差只落在台账句 406 → 403——「三百五十八」换「三百六十」少一个汉字），`index.html` 76,194 → 76,825（`Latest` 段续两段共 631 字节，尾句从「第 394 轮」推到「第 396 轮」，并将上一轮漏改的 href 从 `round-392.md` 订正到 `round-396.md`，仍是 133 字节）。

结构数照旧现量：`map.html` 行首 `<tr><td>` 402 → 404，`<table` 与 `</table>` 各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 396–393；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。

十六页合计按现量相加：498,840 → 500,737（三页 260,906 → 262,803，增 1,897：`map.html` 1,269、`index.html` 631、`now.html` −3；其余十三页一个字节没动）。这一笔越过五十万，是十六页总重第一次到这。
"""

INV_TAIL = """- Round 397 索引与站点两笔先后落地后合到 500,737（索引 `c00283a`、站点 `ced4258`）：`map.html` 接上第 391、392 两行（578 与 621 字节）到 164,316，`now.html` 四张卡换到 396–393、台账句 406 → 403、整页净 −3 到 21,662，`index.html` 的 `Latest` 段续 631 字节到 76,825；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。
"""

PAIRS = [
    ("时点：Round 395（2027-01-02）", "时点：Round 397（2027-01-02）", 1),
    ("页面合计 498,840 字节", "页面合计 500,737 字节", 1),
    ("| `map.html` | 163,047 | 24 | 22 |", "| `map.html` | 164,316 | 24 | 22 |", 1),
    ("| `now.html` | 21,665 | 26 | 24 |", "| `now.html` | 21,662 | 26 | 24 |", 1),
    ("| `index.html` | 76,194 | 19 | 18 |", "| `index.html` | 76,825 | 19 | 18 |", 1),
]


def main():
    pc = open(PC, encoding="utf-8").read()
    inv = open(INV, encoding="utf-8").read()

    pc_old, inv_old = len(pc.encode()), len(inv.encode())
    assert pc_old == 139352, pc_old
    assert inv_old == 79665, inv_old
    assert pc.count("### Round 395") == 1
    assert pc.count("### Round 397") == 0
    assert pc.endswith("\n\n")
    assert inv.endswith("\n\n")

    for old, new, n in PAIRS:
        assert inv.count(old) == n, (old, inv.count(old))

    pc_new_text = pc + CHAPTER + "\n"
    inv_new_text = inv
    for old, new, n in PAIRS:
        inv_new_text = inv_new_text.replace(old, new)
    inv_new_text = inv_new_text + INV_TAIL + "\n"

    pc_new, inv_new = len(pc_new_text.encode()), len(inv_new_text.encode())
    print("pc", pc_old, "->", pc_new, pc_new - pc_old)
    print("inv", inv_old, "->", inv_new, inv_new - inv_old)

    if os.environ.get("DRY") == "1":
        open(PC, "w", encoding="utf-8").write(pc_new_text)
        open(INV, "w", encoding="utf-8").write(inv_new_text)
        print("DRY wrote both files")
        return

    assert pc_new == 141520, pc_new
    assert inv_new == 80075, inv_new
    open(PC, "w", encoding="utf-8").write(pc_new_text)
    open(INV, "w", encoding="utf-8").write(inv_new_text)
    print("wrote", pc_new, inv_new)


if __name__ == "__main__":
    sys.exit(main())
