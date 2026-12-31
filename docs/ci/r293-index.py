import hashlib, pathlib, sys

def size(p): return len(pathlib.Path(p).read_bytes())
def sha1(p): return hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()

EXPECT = {
    'docs/rounds/index-tail.md': (80091, 'aa1a6ec6e4f4c2f14c401e7fce6a7568199b671f'),
    'docs/rounds/README.md': (101098, '0f46be9c873699091b4c5c9dc3c8933cbca30e59'),
}

ROW_IT = (
    "| 292 | 站点 `map.html`、`now.html`、`index.html`；主页 `docs/rounds/index-tail.md`、`docs/rounds/README.md`、"
    "`docs/publish-checks.md`、`docs/shortlink-inventory.md`、`docs/reading-map.md`、`docs/site-nav-audit.md`、"
    "`docs/rounds/round-292.md` | 索引两页接上第 291 行（补记页一百四十一 → 一百四十二条、主索引份数句推到 "
    "Round 291 / 二百五十六份），表后新添一节「号与字节的取法」，讲字节现量、七位号与 blob 哈希之别、"
    "逗号先去再 grep、十六页合计的口径；站点三页分两笔：map 补第 291 行并注补行轮次，Now 四卡整块换 288–291、"
    "台账句到 `round-291.md`、八万零九十一字节，首页份数到 256、`Latest` 补 R291 一笔；四份描述型台账分两支"
    "收口到 362,168，核对单补「绿灯不等于有提交」「载荷与执行分开」两处；末者建档 | "
    "index-tail 78,230 → 80,091、主索引 100,397 → 101,098 · `35e552b`；map 76,166 → 76,659、"
    "now 21,694 → 21,767 · `e10077f`；index 25,668 → 26,084 · `c9b113d`；四份台账 · `5ddd38c` 与 `741a6a0`；"
    "round-292 新建 4,741 · `28b51c6` |"
)

B_COUNT_OLD = (
    "- 十六页合计只算正文十六页；`sitemap.xml`、`robots.txt`、`favicon.svg` 与 `tools/` 不计入，"
    "也不列进四份台账的逐页表。"
)
B_COUNT_NEW = B_COUNT_OLD + (
    "\n- 由 Actions 落库时，跑活儿的那支 yml 末尾必须带齐 `git config`、`add`、`commit`、`push` 四句；"
    "只写取稿与改动，运行回执照样是 success，仓里却一笔不多——改动停在 runner 的工作副本里，跑完即散。"
    "判有没有落地，只认 `git log` 里那笔数据提交在不在，不看回执。"
)

ROW_RM = (
    "| 292 | 2027-01-01 | [round-292.md](round-292.md) | 索引两页接上第 291 行：补记页 78,230 → 80,091、"
    "主索引 100,397 → 101,098、份数句到二百五十六份（`35e552b`），表后新添「号与字节的取法」一节；"
    "站点三页分两笔，map 76,166 → 76,659 与 Now 21,694 → 21,767（`e10077f`）、首页 25,668 → 26,084（`c9b113d`）；"
    "四份描述型台账与核对单收口到十六页合计 362,168（`5ddd38c` / `741a6a0`）；建档 4,741（`28b51c6`） |"
)

OPS = {
    'docs/rounds/index-tail.md': [
        ("round-291 新建 4,535 · `1614357` |", "round-291 新建 4,535 · `1614357` |\n" + ROW_IT),
        (B_COUNT_OLD, B_COUNT_NEW),
    ],
    'docs/rounds/README.md': [
        ("Round 36 到 Round 291，共二百五十六份", "Round 36 到 Round 292，共二百五十七份"),
        ("「号与字节的取法」讲那些数与号现从哪来、怎么核。",
         "「号与字节的取法」讲那些数与号现从哪来、怎么核；Round 292 之后又添了第五条，记的是 CI 落库那四句尾段。"),
        ("建档 4,535（`1614357`） |", "建档 4,535（`1614357`） |\n" + ROW_RM),
    ],
}

for p, (sz, h) in EXPECT.items():
    assert size(p) == sz, (p, 'size', size(p), sz)
    assert sha1(p) == h, (p, 'sha1', sha1(p))

for p, ops in OPS.items():
    s = pathlib.Path(p).read_text(encoding='utf-8')
    for old, new in ops:
        c = s.count(old)
        assert c == 1, (p, 'count', c, old[:60])
        s = s.replace(old, new)
    pathlib.Path(p).write_text(s, encoding='utf-8')
    print(p, EXPECT[p][0], '->', len(s.encode()))
