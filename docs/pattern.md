# Consistency check pattern

## The idea in one paragraph

One question should have one answer, whatever phrasing a person chooses. In this pattern each evaluation question is asked in two phrasings, each pair of answers is compared on the key point, pairs that agree are counted as consistent, and pairs that disagree are flagged for review by a person. The pattern is drawn from LLM evaluation work connected to the published GenAI bias mitigation research of Nirmeet Rao, identifier IJISRT24JUL1248, where uneven treatment across phrasings is exactly the kind of gap an evaluation should surface.

## Why paired testing finds gaps that single prompt testing misses

A single prompt test measures one phrasing and reports one score. It cannot show whether the score belongs to the question or only to the wording that happened to be tested. Paired testing holds the question fixed and varies the wording, so a difference in the answers points at the wording as the cause. That is the gap that matters to a real user, who will phrase the question in their own words and still deserves the same answer.

## Why a disagreement is flagged instead of averaged

Averaging two answers hides the problem. If one answer says a limit is 500 dollars and the other says the limit is 900 dollars, the pair contains an error, and a combined score would report partial success for a question a user would experience as simply wrong. Flagging the pair keeps the disagreement visible at the moment it can still be fixed, and it gives a reviewer both answers side by side.

## Why both variants are required

A comparison needs two sides. A pair that arrives with one answer missing cannot be judged consistent or inconsistent, and counting it either way would invent a result. Rejecting it at intake as a missing variant keeps the reported counts honest: every accepted pair was actually compared.

## Rules the demo enforces

1. Intake accepts each pair identifier once. A repeated identifier is rejected as a duplicate item.
2. A pair with no identifier is rejected as a missing identifier.
3. A pair with a missing answer variant is rejected as a missing variant.
4. Accepted pairs are compared after simple normalizing of case and spacing.
5. Pairs whose answers agree are counted as consistent.
6. Pairs whose answers disagree are flagged for review, in the order they arrived.

## What the demo shows, and what it does not show

The demo shows the paired comparison flow at miniature scale: 10 pairs received, 7 accepted, 4 consistent, and 3 flagged for review, with all checks passing. It does not show the research, any real model, any live answer collection, or any real evaluation set, and it claims no new result. It is a reference implementation of the consistency check, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any evaluation where wording should not change the answer: support answers, policy questions, product facts, and any setting where two groups of users may phrase the same need in different words. The companion eval harness in this series covers the wider evaluation flow, and this pattern covers the paired comparison inside it.

## Links

1. LLM eval harness: https://github.com/zaczee77/llm-eval-harness
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
