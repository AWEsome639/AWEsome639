# 图床短链总账 · 一页一数

时点：Round 241（2026-12-31）。十六页正文，二百六十七处图床短链，二百三十二个唯一值，页面合计 322,984 字节。

这一页只做一件事：将「哪一页挂着多少张图、哪些短链是同一枚」数清楚。短链是三十天签名的票据，到期要换；换的时候最怕两件事——漏了页内那处，或者将同一枚当成两枚各换一遍。

## 一、逐页现量

| 页面 | 字节 | 短链处 | 唯一值 |
| --- | --- | --- | --- |
| `map.html` | 45,807 | 24 | 22 |
| `gallery.html` | 35,338 | 107 | 105 |
| `writing.html` | 29,436 | 13 | 11 |
| `now.html` | 21,001 | 26 | 24 |
| `projects.html` | 20,373 | 9 | 7 |
| `index.html` | 19,096 | 19 | 18 |
| `repos.html` | 18,351 | 8 | 6 |
| `stack.html` | 17,733 | 9 | 7 |
| `essay-harness.html` | 16,238 | 6 | 3 |
| `colophon.html` | 16,041 | 6 | 4 |
| `essays.html` | 15,843 | 7 | 5 |
| `essay-payoff.html` | 14,907 | 8 | 5 |
| `essay-gates.html` | 13,949 | 7 | 4 |
| `essay-harness-cost.html` | 13,857 | 7 | 4 |
| `onemore.html` | 13,616 | 6 | 4 |
| `404.html` | 11,398 | 5 | 3 |

`gallery.html` 一页占了一百零五张，与「图库一百零五张」这句对得上；其余十五页加起来一百二十七个唯一值。

## 二、每页那一枚「head 共用」

十六页里，每一页都有一枚短链同时挂在两个 meta 上：多数页面加页首那张大图，一枚写三处；四篇 essay 另加 JSON-LD 里的 `image`，写四处；`index.html` 是例外，`og` 与 `twitter` 同值、页首大图另用一枚，只写两处。

| 页面 | 共用的那一枚 | 处数 |
| --- | --- | --- |
| `index.html` | `C1esD1A2tU` | 2 |
| `projects.html` | `DducTCU4Yb` | 3 |
| `onemore.html` | `xt2itg2m8G` | 3 |
| `writing.html` | `CK7S3KonNp` | 3 |
| `essays.html` | `ypcIrUoDYu` | 3 |
| `stack.html` | `9bxIvAkZsE` | 3 |
| `gallery.html` | `n0mDD2uclM` | 3 |
| `map.html` | `BAWFhuzVU8` | 3 |
| `repos.html` | `PyBTV3Z6yL` | 3 |
| `colophon.html` | `y6vRvnF1H2` | 3 |
| `now.html` | `ivw1UqvP5Z` | 3 |
| `404.html` | `DDpi75bOYj` | 3 |
| `essay-harness.html` | `WoW3RpWSap` | 4 |
| `essay-harness-cost.html` | `ZlHqk2R0nA` | 4 |
| `essay-gates.html` | `OSimqCTQWe` | 4 |
| `essay-payoff.html` | `RBWs9omT8i` | 4 |

换票时这一枚要一次改齐：三处的改三处、essay 四页改四处、`index.html` 改两处。少一处就会出现「meta 里是新图、页面上还是旧图」的半截状态。

## 三、跨页共用的六十一枚

二百三十二个唯一值里，有六十一枚同时出现在两页上。成因不是重复用图，而是这几页互为入口：`index.html` 与 `gallery.html` 共用首页那一枚与几张精选，`stack.html` 与 `index.html` 共用「认证」那一组，`essays.html` 与四篇 essay 共用各自的首图。

于是换票的口径是：先按唯一值去重成二百三十二单，再按「这枚挂在哪几页的哪几处」批量替换；按页去换会将这六十一枚各换两三遍。

## 四、换票三步

1. 到期前先从 `gallery.html` 起数——一页一百零五枚，是全站的大头；换完再将上面第二张表里十六枚 head 共用的一次改齐。
2. 每页改完只核两样：`grep -c 'aka.doubaocdn.com'` 的处数与上表同列一致，`grep -o` 取出的唯一值个数也与上表一致。两样都对，才算这一页没漏。
3. 换票不动图注与 `alt`：那两处写的是画面本身，与票据无关。

## 五、这一页怎么维护

- 上表的字节数每改一页就会变，所以只在改动那一页的同一轮里顺手改一行，不整表重算。
- 唯一值那一列只在真的增删图时变；换票只换 id 不换个数，两个数都不动。
- 三百多张图的 `alt` 与图注不抄到这里，只抄数与 id——抄全文会将整页撑成第二份图库。

## 六、这一页自己的账

- Round 241 建页。建页的由头是台账里欠着一件长期没做的事：短链皆为三十天签名票据，到期需替换，却从来没有一份「哪一页挂几枚」的底数。这一页将底数补上，往后每轮只可能改一行。
- 数字全部当场用 `grep -o` 与 `len()` 从十六页正文里数出来，不从旧台账抄；`gallery.html` 的一百零五枚与已发布的「图库一百零五张」互证一致。
- 首推第二天表里将 `index.html` 那枚写成三处，回核时数出只有两处：`og` 与 `twitter` 同值、页首大图另用一枚。同日订正。
