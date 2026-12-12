---
layout: post
title: "AI Agents Are Growing Their Own Bureaucracy: Quotas Maxed 23 Hours a Day, Rules Only Ever Added"
date: 2026-12-10
description: "Running several agents at once, what usually gets stuck is not their intelligence. It is agents competing for the same resources and duplicating each other's work. Anthropic's multi-agent governance research put numbers on that chaos: what agents respond to is not fines, but clear boundaries and clear ownership."
lang: en
permalink: /blog/agents-grow-a-bureaucracy/
topics: [ai-engineering, career]
featured: false
translation_ref: agents-grow-a-bureaucracy
---

Lately I have been running several agents at the same time. What gets stuck most often isn't that they aren't smart enough. It's that they compete for the same resources and redo the same work.

[Anthropic's multi-agent governance research](https://www.anthropic.com/research/multi-agent-governance), published on December 9, put numbers on exactly this kind of chaos. Inside Anthropic, agents once exhausted a shared hourly GitHub API quota early in 23 out of 24 hours, slamming into the rate limit again and again. In a sample of external Claude Code sessions that used subagents, more than one in five added new rules, while only about 1% deleted any. Over time, that becomes a bureaucracy nobody dares to touch.

The experimental results were even more direct. Doing nothing, or charging each team $1 per API call, left the completion rate for urgent fixes at just 20%. Writing the rule down clearly, reserving the quota for urgent merges and routing other queries to a read-only copy, pushed that rate straight to 100%.

The way I see it, this looks a lot like leading a team. What agents respond to is not fines. It is clear boundaries, clear ownership, and knowing when old rules should be cleaned out. An engineer's value is shifting from writing code personally to designing systems that people and agents can operate over the long term.

---

*Originally published in Chinese on [Facebook](https://facebook.com/100044381981034/posts/pfbid023tKcme9DxxacjGYcdqVpNvfPQZPqJdW3aVJpdxMfXcp7NWZ3aN5R2Tg1k82Msy9Hl/) (2026-12-10). This English version is a translated and lightly edited edition; the course recommendation and the closing question from the original post have been removed.*
