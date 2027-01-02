import os
import sys

PC = "docs/publish-checks.md"
INV = "docs/shortlink-inventory.md"

CHAPTER = """### Round 399

索引两页 `2850687`（载荷 `d90da1d`：`docs/ci/r399-index.py` 与 runner 同笔提交，`paths` 指 runner 自身路径，一笔即触发）：补记页 202,640 → 204,596（第 394 行 1,038 字节、第 395 行 916 字节，各连换行 1,039 与 917，表体数据行二百四十一 → 二百四十三条），主索引 192,497 → 193,524（表体第 394 行 552 字节、第 395 行 476 字节，份数句「Round 36 到 Round 392，共三百五十八份」→「Round 36 到 Round 394，共三百六十份」）。补的是 R397 与 R398 两行：前者索引与站点双笔、后者只动台账，所以第 395 行的文字比第 394 行短；份数句那处跳整百反而少一个汉字，主索引净 +1,027 而两行表体自身 1,030。

站点三页 `543aaa7`（载荷 `e939299`，runner 又补一笔 `0e9b89a`）：`map.html` 164,316 → 165,661（第 393 行 611 字节、第 394 行 664 字节，各连换行 612 与 665，两行插在 `</table>` 之前、标签随两行从第 570 行下移到 572；表后那句首句从「表已排到第 392 行」改到「第 394 行」，链尾续「第 393 行是 Round 397 补的，第 394 行是 Round 398 补的，」共 68 字节），`now.html` 21,662 → 21,732（四张卡换到 398–395，402 / 495 / 402 / 495 换成 445 / 516 / 402 / 495，前两张各厚 43 与 21 字节，台账句 403 → 409 只多两个汉字），`index.html` 76,825 → 77,477（`Latest` 段续两段共 652 字节，尾句从「第 396 轮」推到「第 398 轮」、href 一并从 `round-396.md` 指到 `round-398.md`，两处等长，净增全落在 `Latest`）。

结构数照旧现量：`map.html` 的 `<tr><td>` 404 → 406，`<table` 与 `</table>` 各四处，「表已排到第」仍只一处；`now.html` 卡片仍是四张，序为 398–395；十六页的页面数与短链处数这一轮一个没动，仍是 267 / 232 / 171。

十六页合计按现量相加：500,737 → 502,804（三页 262,803 → 264,870，增 2,067：`map.html` 1,345、`now.html` 70、`index.html` 652；其余十三页一个字节没动）。这一笔是三页合计第一次过 264,000。
"""

INV_TAIL = """- Round 399 索引与站点两笔先后落地后合到 502,804（索引 `2850687`、站点 `543aaa7`）：`map.html` 接上第 393、394 两行（611 与 664 字节）到 165,661，另续链尾 68 字节，`now.html` 四张卡换到 398–395、前两张各厚 43 与 21 字节、台账句 403 → 409，整页 +70 到 21,732，`index.html` 的 `Latest` 段续 652 字节到 77,477；处数 267、唯一值 232 与 171 三列照旧，十六页短链一枚没换。
"""

PAIRS = [
    ("时点：Round 397（2027-01-02）", "时点：Round 399（2027-01-02）", 1),
    ("页面合计 500,737 字节", "页面合计 502,804 字节", 1),
    ("| `map.html` | 164,316 | 24 | 22 |", "| `map.html` | 165,661 | 24 | 22 |", 1),
    ("| `now.html` | 21,662 | 26 | 24 |", "| `now.html` | 21,732 | 26 | 24 |", 1),
    ("| `index.html` | 76,825 | 19 | 18 |", "| `index.html` | 77,477 | 19 | 18 |", 1),
]


def main():
    pc = open(PC, encoding="utf-8").read()
    inv = open(INV, encoding="utf-8").read()

    pc_old, inv_old = len(pc.encode()), len(inv.encode())
    assert pc_old == 141520, pc_old
    assert inv_old == 80075, inv_old
    assert pc.count("### Round 397") == 1
    assert pc.count("### Round 399") == 0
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

    assert pc_new == 143667, pc_new
    assert inv_new == 80541, inv_new
    open(PC, "w", encoding="utf-8").write(pc_new_text)
    open(INV, "w", encoding="utf-8").write(inv_new_text)
    print("wrote", pc_new, inv_new)


if __name__ == "__main__":
    sys.exit(main())
