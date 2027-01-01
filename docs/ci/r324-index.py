import os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

TAIL = ROOT / "docs/rounds/index-tail.md"
READ = ROOT / "docs/rounds/README.md"

ROW_T = "| 323 | 站点 `map.html`、`now.html`、`index.html`、`ci/`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、`docs/rounds/round-323.md` | 索引两页接上第 322 行（补记页表行一百七十三 → 一百七十四条、主索引份数句推到 Round 323 / 二百八十八份）；站点三页一笔：map 补第 322 行、到 106,476，两段表后句一起推到 322 与 321，now 四卡换 322–319、台账句到 `round-322.md` / 一百七十三条 / 十二万二千七百七十七字节 / 第 322 行、到 21,801，首页 `Latest` 补 R322 一段、到 41,636；四份描述型台账分两支收口到 407,913；末者建档。这一轮的坑长在断言上：本机载荷带着三段分区注释推上去被省掉，`diff` 报三处差异全是注释行，行为一字不差；判四张卡顺序的切片宽度连红两次才落到九位。 | index-tail 121,402 → 122,777、主索引 130,517 → 131,949 · `1c54109`；map 105,579 → 106,476、now 21,785 → 21,801、index 40,963 → 41,636 · `984a260`；核对单 56,848 → 57,823、短链总账 45,068 → 45,886 · `55da730`；阅读地图 86,148 → 86,872、导航审计 38,517 → 39,346 · `56bd4d4`；round-323 新建 2,702 · `4fa8efa` |"

ROW_R = "| 323 | 2027-01-01 | [round-323.md](round-323.md) | 索引两页接上第 322 行：补记页 121,402 → 122,777、主索引 130,517 → 131,949、份数句到二百八十八份（`1c54109`）；站点三页一笔，map 接上第 322 行、到 106,476，now 四卡换 322–319、到 21,801，首页补 R322 一段、到 41,636（`984a260`），十六页合计 407,913；四份描述型台账分两支收口（`55da730` / `56bd4d4`），建档 2,702（`4fa8efa`）；索引两页表行到一百七十四条。这一轮本机载荷带着三段分区注释推上去被省掉，`diff` 报三处差异全是注释行，行为一字不差，往回比对时先看差异是不是注释。 |"

ADD = " Round 323 五笔数据、两仓次序照旧：索引两页先接第 322 行，站点三页随后接第 322 行，四份描述型台账分两支收口，末者建档。这一轮两支载荷从本机推上去时把三段分区注释省了，`diff` 报三处差异却全是注释行，行为一字不差；注释少了之后每段上下文行号都挪，`diff` 的 hunk 头也一并错位，要看内容就逐行看。判四张卡顺序的切片宽度连红两次，先九位切出空串、再十位把尾点算进去，第三刀才落在九位。索引两页到 122,777 / 131,949，站点三页到 106,476 / 21,801 / 41,636，十六页合计 407,913，首破四十万之后连着十四轮往上涨。"


def main():
    st = TAIL.read_text()
    L = st.split("\n")
    idx = None
    for i, l in enumerate(L):
        if l.startswith("| 322 | 站点 "):
            assert idx is None
            idx = i
    assert idx is not None
    assert L[idx + 1] == ""
    base = len(st.encode())
    L.insert(idx + 1, ROW_T)
    out = "\n".join(L)
    assert out.endswith("\n")
    assert base == 122777, base
    print("index-tail", base, "->", len(out.encode()))
    if not os.environ.get("DRY"):
        TAIL.write_text(out)

    sr = READ.read_text()
    R = sr.split("\n")
    head = "Round 36 到 Round 322，共二百八十七份"
    assert R[18].startswith(head), R[18][:40]
    assert sr.count(head) == 1
    R[18] = R[18].replace(head, "Round 36 到 Round 323，共二百八十八份", 1) + ADD
    j = None
    for i, l in enumerate(R):
        if l.startswith("| 322 | 2027-01-01 | [round-322.md]"):
            assert j is None
            j = i
    assert j is not None
    assert R[j + 1] == ""
    R.insert(j + 1, ROW_R)
    out2 = "\n".join(R)
    assert out2.endswith("\n")
    assert len(sr.encode()) == 131949
    print("README", 131949, "->", len(out2.encode()))
    if not os.environ.get("DRY"):
        READ.write_text(out2)


main()
