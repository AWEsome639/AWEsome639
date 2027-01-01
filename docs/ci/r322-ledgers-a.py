import os, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent.parent

s1 = ROOT / "docs/shortlink-inventory.md"
a = s1.read_text(encoding="utf-8")
L = a.split("\n")
assert L[2].startswith("时点：Round 321（2027-01-01）。十六页正文")
assert L[2].count("页面合计 404,914 字节。") == 1
L[2] = L[2].replace("Round 321（2027-01-01）", "Round 322（2027-01-01）")
L[2] = L[2].replace("页面合计 404,914 字节。", "页面合计 406,327 字节。")
rows = {"| `map.html` | 104,685 |": "| `map.html` | 105,579 |",
        "| `now.html` | 21,795 |": "| `now.html` | 21,785 |",
        "| `index.html` | 40,434 |": "| `index.html` | 40,963 |"}
for k, v in rows.items():
    hit = [n for n, l in enumerate(L) if l.startswith(k)]
    assert len(hit) == 1, (k, hit)
    L[hit[0]] = L[hit[0]].replace(k, v)
a = "\n".join(L)
assert a.count("| `map.html` | 105,579 |") == 1
assert a.count("上一段并行句改到第 320 行") == 1
a = a.replace("上一段并行句改到第 320 行", "上一段那句改到第 320 行")

BULLET = "- Round 322 换数到 R322：`map.html` 接上第 321 行（新行 825 字节）、两段「表已排到第 N 行」各添一句（上一段改到第 321 行并续「第 321 行是 Round 322 补的」、下一段改到第 320 行并续「第 320 行是 Round 321 补的」，各 34 字节），到 105,579（长 894 字节）；`now.html` 的四张卡从 316–319 换到 317–320，新卡 484 字节、挤掉的 317 那行 497，台账句里「一百七十一条→一百七十二条」与「十二万零一百零七→十二万一千四百零二」合起来多三字节，相抵净短 10 字节，全页到 21,785（连着六轮往短里走）；`index.html` 的 `Latest` 补 R321 一段、末句改指 `round-321`、到 40,963（长 529）。三页合计 404,914 → 406,327（+1,413）。短链仍二百六十七处，这一轮一张未增。"
a = a.rstrip("\n") + "\n" + BULLET + "\n"
a = a.rstrip("\n") + "\n"

p1 = ROOT / "docs/publish-checks.md"
b = p1.read_text(encoding="utf-8")
SEG = "\n\n".join([
    "Round 322。一轮里出现两个「第 321 行」，指的却不是同一张表：补记页那一行是轮次账（第 321 行记 Round 321 做过什么），站点第六节那一行是表行账（第 321 行是 Round 322 补的）。同号不同义，写之前先问是哪一个，别拿一处改另一处。",
    "`now.html` 里同一个档案名会同时出现在两处：台账句写「现写到 `round-321.md`」，新卡也指着 `round-321.md`。所以删被挤掉的那张卡，只能按 href 全串认，不能按档案名认，也不能数出现次数，数出来必是二。",
    "一份载荷只错一个字时，字节数与干跑一般多，靠体积看不出来。这一轮的索引载荷里「要收口整段重写」前面那个字写成了繁体，长度一模一样的，`diff` 逐字才发现。凡短句里有用字拿不准的，改写成不含那个字的说法，比反复拼音准。「同一路径连推三次才定稿」也可接受：commit 会多两笔，数据提交只认最后一笔，台账只记落定的那一次。",
])
assert b.endswith("\n")
out = b.rstrip("\n") + "\n\n" + SEG + "\n"

if os.environ.get("DRY"):
    print(len(a.encode()), len(out.encode()))
    sys.exit(0)
s1.write_text(a, encoding="utf-8")
p1.write_text(out, encoding="utf-8")
print(len(a.encode()), len(out.encode()))
