---
layout: post
title: "AI agent 自己長出官僚體系：額度撞滿 23 小時，規則只加不刪"
date: 2026-12-10
description: "同時開好幾個 agent 做事，最常卡住的不是它們不夠聰明，而是互相搶資源、重複做同一件事。Anthropic 的多 agent 治理研究把這種混亂量化了：agent 吃的不是罰錢，而是清楚的邊界與責任歸屬。"
lang: zh
permalink: /zh/blog/agents-grow-a-bureaucracy/
topics: [ai-engineering, career]
featured: false
translation_ref: agents-grow-a-bureaucracy
---

最近我同時開好幾個 agent 做事，最常卡住的不是它們不夠聰明，而是互相搶資源、重複做同一件事。

[Anthropic 12/9 公布的多 agent 治理研究](https://www.anthropic.com/research/multi-agent-governance)，正好把這種混亂量化了。他們內部曾有 agent 在 24 小時裡，有 23 個小時都提早把共用的 GitHub API 每小時額度用光、被限流擋下來；外部有 subagent 的 Claude Code session 樣本裡，超過五分之一會新增規則，刪掉規則的卻只有約 1%。久了，就變成沒人敢動的官僚體系。

實驗結果更直接：什麼都不做，或每次 API 呼叫向團隊收 1 美元，緊急修復完成率都只有 20%；把規則寫清楚，額度只能用在緊急合併、其他查詢走唯讀副本，完成率直接拉到 100%。

我看這跟帶團隊很像。agent 吃的不是罰錢，而是清楚的邊界、責任歸屬，還有舊規則什麼時候該清掉。工程師的價值，正從自己寫 code，轉向替人與 agent 設計能長久運作的制度。

---

*本文原發表於 [Facebook](https://facebook.com/100044381981034/posts/pfbid023tKcme9DxxacjGYcdqVpNvfPQZPqJdW3aVJpdxMfXcp7NWZ3aN5R2Tg1k82Msy9Hl/)（2026-12-10），搬到 Blog 時做了輕度編輯，並刪除了文末的課程推薦段落與互動提問。*
