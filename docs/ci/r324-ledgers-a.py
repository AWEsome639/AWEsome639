import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SL = ROOT / "docs/shortlink-inventory.md"
PC = ROOT / "docs/publish-checks.md"

NEW_HEAD = "时点：Round 324（2027-01-01）。十六页正文，二百六十七处图床短链；逐页唯一值相加二百三十二个，全站去重一百七十一个（差额正是跨页共用的六十一枚）；页面合计 409,497 字节。"

BULLET = "- Round 324 换数到 R324：`map.html` 接上第 323 行（新行 831 字节）、两段「表已排到第 N 行」各添一句（上一段改到第 323 行并续「第 323 行是 Round 324 补的」、下一段改到第 322 行并续「第 322 行是 Round 323 补的」，各 34 字节），到 107,376（长 900 字节）；`now.html` 的四张卡从 319–322 换到 320–323，新卡 477 字节、挤掉的 319 那行 482，台账句四处替换字数全等，相抵净短 5 字节，全页到 21,796（连着六轮往短里走之后，上一轮长了一回、这一轮又短回去了）；`index.html` 的 `Latest` 补 R323 一段、末句改指 `round-323`、到 42,325（长 689）。三页合计 407,913 → 409,497（+1,584）。短链仍二百六十七处，这一轮一张未增。"

P1 = "Round 324。将载荷抄进调用参数，是另一次转写：干跑量的是本机那一稿，落地量的是抄进去的那一版。这一轮站点载荷本机 6,241 字节、抄进去 6,232，差在「每段上下文行号」被抄成「每段行号」，落地 42,325 比干跑的 42,334 少九字节——内容没坏，只是那一句短了一截。往后凡长载荷，落地字节与干跑字节要对上同一张单子，差一个数就回查差在哪一句。"

P2 = "字节断言别拿 `len(str)` 顶。这一轮的索引载荷首版写 `base = len(st)`，量出来 77,025，与真值 122,777 差着四万多——那是字数，不是字节。凡断言体积，一律 `len(x.encode())`；这一条与「真字节只认 `git cat-file -s`」是一路的两个口子，同一页两张单子对数时最容易在这里对不上。"

P3 = "按「整行长度」做哨兵，比按子串计数稳。`now.html` 的台账句那一条要先断言整行 409 字节、再逐处替换；档案名与卡片同名，若写 `count(round-323.md) == 1` 必红，按行首（六空格加 `<li><b>台账</b><span>`）与行长两条一起卡，替换前就知道自己抓对了行。"


def main():
    s = SL.read_text()
    n0 = len(s.encode())
    assert n0 == 45886, n0
    L = s.split("\n")
    assert L[2].startswith("时点：Round 323（2027-01-01）。")
    L[2] = NEW_HEAD
    assert L[10] == "| `map.html` | 106,476 | 24 | 22 |"
    assert L[13] == "| `now.html` | 21,801 | 26 | 24 |"
    assert L[15] == "| `index.html` | 41,636 | 19 | 18 |"
    L[10] = "| `map.html` | 107,376 | 24 | 22 |"
    L[13] = "| `now.html` | 21,796 | 26 | 24 |"
    L[15] = "| `index.html` | 42,325 | 19 | 18 |"
    assert s.count("407,913") == 2, s.count("407,913")
    assert L[-1] == ""
    assert L[-2].startswith("- Round 323 换数到 R323")
    L.insert(len(L) - 1, BULLET)
    out = "\n".join(L)
    assert out.endswith("\n")
    assert out.count("409,497") == 2, out.count("409,497")
    print("shortlink", n0, "->", len(out.encode()))
    if not os.environ.get("DRY"):
        SL.write_text(out)

    p = PC.read_text()
    m0 = len(p.encode())
    assert m0 == 57823, m0
    assert p.endswith("两件事各走一遍。\n")
    assert p.count("两件事各走一遍。") == 1
    tail = "\n\n" + P1 + "\n\n" + P2 + "\n\n" + P3 + "\n"
    outp = p.rstrip("\n") + tail
    assert outp.endswith("\n")
    print("publish-checks", m0, "->", len(outp.encode()))
    if not os.environ.get("DRY"):
        PC.write_text(outp)


main()
