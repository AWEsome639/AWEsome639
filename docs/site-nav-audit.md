# 十六页导航对照

2026-12-31 实测。这一页只记一件事：十六个页面的顶部导航里，各自放了哪几个本地页。

数不是凭印象写的——脚本将每页 `<nav>` 里的 `<a href>` 全取出来，只留 `.html` 结尾的，再跟十一页的标准集对照，缺哪个就记哪个。改导航前先看这张表，免得补了一页漏了另一页。

## 一、对照表

| 页 | 字节 | nav 条数 | 缺的本地页 |
| --- | --- | --- | --- |
| `index.html` | 17,813 | 16 | — |
| `projects.html` | 20,373 | 13 | `index` |
| `onemore.html` | 13,616 | 12 | — |
| `writing.html` | 29,436 | 9 | `onemore` `colophon` `now` |
| `essays.html` | 15,843 | 12 | `index` |
| `stack.html` | 17,035 | 11 | — （本轮补齐 `onemore` `now`） |
| `gallery.html` | 35,338 | 9 | `index` `onemore` `now` |
| `map.html` | 45,807 | 12 | — |
| `repos.html` | 18,351 | 12 | — |
| `colophon.html` | 13,990 | 11 | `index` `now` |
| `now.html` | 20,649 | 11 | `index` |
| `404.html` | 9,958 | 12 | `index` |
| `essay-harness.html` | 16,238 | 16 | — |
| `essay-harness-cost.html` | 13,856 | 15 | — |
| `essay-gates.html` | 13,949 | 15 | — |
| `essay-payoff.html` | 14,907 | 15 | — |

标准集十一页：`index` `projects` `onemore` `writing` `essays` `stack` `gallery` `map` `repos` `colophon` `now`。自己指自己那一项不计缺。

## 二、三处真缺口

| 页 | 缺什么 | 为什么算缺口 |
| --- | --- | --- |
| `writing.html` | `onemore` `colophon` `now` | 这一页是全站第二长的一页，读者在这里停得久，却没有通到 One More 与 Now 的路；只有仓库页与图库页在手边 |
| `gallery.html` | `index` `onemore` `now` | 图库进来的人常常是看单张图，没有回主页的胶囊，只能翻到页脚 |
| `colophon.html` | `index` `now` | 记账页最该能回到「最近在做什么」，现在这条链断着 |

## 三、一处反直觉

四篇 Essay 的导航反而最全：`essay-harness.html` 十六条，另三篇十五条，本地页一个不缺，还多挂了 001–004 互相之间的跳转。正文页（projects / essays / now / colophon / 404）反而普遍没有 `index` 这一颗。

这一条只记事实，不改「没有 Home 是不是有意留白」这个判断——真要补，先确认别处不是刻意少挂一颗，免得两边来回改。

## 四、补的时候按什么走

- 一页一条 commit，整篇内联，不切片；一次一处改动，回拉 diff 只看那一处。
- 字节先量：`gallery.html` 35,338 与 `writing.html` 29,436 都超出目前验证过的单次内联体量（21,837 已过，29,436 基线本身没过），这两页的导航缺口先记着，等通道解决再补。
- 补完顺手更新本表：将「缺的本地页」那一格改成「—」，并在后面注明是哪一轮补的。

## 五、这一页自己的账

- R191（2026-12-31）：`stack.html` 补 `onemore` 与 `now` 两颗胶囊，nav 从九条到十一条；同轮新开 §07「走法」将十六页按「你想知道什么」串成一张五行的表。全表其余十五行照实测填，未动。
