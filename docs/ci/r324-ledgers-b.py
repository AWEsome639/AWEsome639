import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
RM = ROOT / "docs/reading-map.md"
NA = ROOT / "docs/site-nav-audit.md"

P1 = "Round 324 这一轮收口到 409,497：核对单 57,823 → 58,987、短链总账 45,886 → 46,682（`c168964`）、本页与导航审计随之换数。这一轮将 `map.html` 那两段「表已排到第 N 行」推到 323 与 322，仍是两段、仍差一轮；上一轮已说收口要整段重写，这一轮照旧没动它，两段的头一句也只是各改一个数。"

P2 = "索引两页也在这一轮接上第 323 行：补记页 122,777 → 124,122、主索引 131,949 → 133,333（`4d824f7`）；站点三页 106,476 → 107,376 / 21,801 → 21,796 / 41,636 → 42,325（`d8d94f0`），十六页合计到 409,497。两条新行写的都是 R323 那一轮的账：五笔数据、两仓、四份台账加一份建档。"

ENTRY = "- R324（2027-01-01）：`map.html` 轮次表接上第 323 行、到 107,376（新行 831 字节），两段「表已排到第 N 行」一起推 —— 上一段到第 323 行并续「第 323 行是 Round 324 补的」、下一段到第 322 行并续「第 322 行是 Round 323 补的」，各 34 字节；`now.html` 四卡从 319–322 换到 320–323、新卡 477 换掉 319 那行 482，台账句换到 `round-323.md` / 二百八十八份 / 一百七十四条 / 124,122 字节 / 第 323 行，到 21,796；`index.html` 的 `Latest` 补 R323 一段、到 42,325、末句改指 `round-323`，三页合计 407,913 → 409,497。这一轮核到的是转写：将载荷抄进调用参数是另一次手抄，本机 6,241 字节、抄进去 6,232，落地比干跑少九字节，少的是「上下文」三字。"


def main():
    s = RM.read_text()
    n0 = len(s.encode())
    assert n0 == 86872, n0
    L = s.split("\n")
    assert L[4].startswith("表里的字节数是 2027-01-01 当轮（Round 323）的")
    L[4] = L[4].replace("（Round 323）", "（Round 324）", 1)
    assert L[12] == "| 首页 | `index.html` | 41,636 | `984a260` | 自我介绍、精选入口、By the numbers 那一组数字、三个入口各接什么人，与通向其余各页的索引 |"
    L[12] = L[12].replace("| 41,636 | `984a260` |", "| 42,325 | `d8d94f0` |", 1)
    assert L[19].startswith("| Map | `map.html` | 106,476 | `984a260` |")
    L[19] = L[19].replace("| 106,476 | `984a260` |", "| 107,376 | `d8d94f0` |", 1)
    assert L[20].startswith("| Now | `now.html` | 21,801 | `984a260` |")
    L[20] = L[20].replace("| 21,801 | `984a260` |", "| 21,796 | `d8d94f0` |", 1)
    assert L[50] == "| 主索引 | 同仓 `docs/rounds/README.md` | 131,949 字节 | 一轮一行，表体止于第 322 行 |"
    L[50] = "| 主索引 | 同仓 `docs/rounds/README.md` | 133,333 字节 | 一轮一行，表体止于第 323 行 |"
    assert L[51].startswith("| 补记 | 同仓 `docs/rounds/index-tail.md` | 122,777 字节，表行一百七十三条")
    L[51] = L[51].replace("122,777 字节，表行一百七十三条", "124,122 字节，表行一百七十四条", 1).replace("数据 153–322", "数据 153–323", 1)
    assert L[52].startswith("| 落点顺序 | 站点仓 `map.html` 第六节 | 表体止于第 322 行 |")
    L[52] = L[52].replace("表体止于第 322 行", "表体止于第 323 行", 1)
    assert L[54].count("57,823 字节") == 1 and L[54].count("45,886 字节") == 1
    L[54] = L[54].replace("57,823 字节", "58,987 字节", 1).replace("45,886 字节", "46,682 字节", 1)
    assert s.count("409,497") == 0
    assert L[-1] == ""
    assert L[-2].startswith("索引两页也在这一轮接上第 322 行")
    L.insert(len(L) - 1, P1)
    L.insert(len(L) - 1, "")
    L.insert(len(L) - 1, P2)
    out = "\n".join(L)
    assert out.endswith("\n")
    assert out.count("409,497") == 2, out.count("409,497")
    print("reading-map", n0, "->", len(out.encode()))
    if not os.environ.get("DRY"):
        RM.write_text(out)

    a = NA.read_text()
    m0 = len(a.encode())
    assert m0 == 39346, m0
    A = a.split("\n")
    assert A[10] == "| `index.html` | 41,636 | 16 | — |"
    A[10] = "| `index.html` | 42,325 | 16 | — |"
    assert A[17].startswith("| `map.html` | 106,476 | 12 | — （R273 补 271、272 两行")
    assert A[17].endswith("，R323 补第 322 行） |")
    A[17] = A[17].replace("| 106,476 |", "| 107,376 |", 1).replace("，R323 补第 322 行） |", "，R323 补第 322 行，R324 补第 323 行） |", 1)
    assert A[20] == "| `now.html` | 21,801 | 11 | — （首页写作 `./`） |"
    A[20] = "| `now.html` | 21,796 | 11 | — （首页写作 `./`） |"
    assert A[55].endswith("R322 复算 406,327。R323 复算 407,913。")
    A[55] = A[55] + "R324 复算 409,497。"
    assert a.count("409,497") == 0
    assert A[-1] == ""
    assert A[-2].startswith("- R323（2027-01-01）")
    A.insert(len(A) - 1, ENTRY)
    oa = "\n".join(A)
    assert oa.endswith("\n")
    print("nav-audit", m0, "->", len(oa.encode()))
    if not os.environ.get("DRY"):
        NA.write_text(oa)


main()
