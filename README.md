# Consistency check pattern

A pattern note and a small runnable reference demo for checking that the same question asked in two phrasings receives answers that agree on the key point. The pattern is drawn from LLM evaluation work connected to the published GenAI bias mitigation research of Nirmeet Rao, identifier IJISRT24JUL1248. He builds AI native products across healthcare, payments, and enterprise SaaS, and his evaluation work treats a disagreement between two phrasings of one question as a signal worth review rather than a result worth trusting.

## The problem

A model can answer one phrasing of a question well and another phrasing of the same question poorly. A single prompt test would pass the first answer and never see the second. The gap stays hidden until a real user happens to choose the weaker phrasing and receives a different answer to the same question.

The fix is to test questions in pairs. Each pair holds two phrasings of one question and the two answers they produced. Answers that agree are counted as consistent. Answers that disagree are flagged for review by a person, who decides which answer, if either, is right.

## What the pattern requires

1. Every pair carries an identifier and two answer variants. Both variants are required, because a pair with one answer cannot be compared.
2. Intake rejects a pair with no identifier as a missing identifier, a repeated identifier as a duplicate item, and a pair with a missing variant as a missing variant, so one pair never receives two competing records and no comparison runs on half a pair.
3. Comparison uses the agreed key point of each answer. The demo compares the full answer text after simple normalizing of case and spacing, and a real evaluation would compare the key point that the question turns on.
4. A pair whose answers disagree is flagged for review instead of being averaged or passed, because a disagreement means at least one answer is wrong and only a person reading both can tell which.
5. Results are reported as counts of pairs received, pairs accepted, pairs consistent, and pairs flagged, so a reader can see how much of the set was actually compared.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented pairs into the consistency check. Seven pairs are accepted, four pairs are consistent, and three pairs are flagged for review because their answers disagree. All of its built in checks pass.

The docs folder holds the pattern note: why paired testing finds gaps that single prompt testing misses, why a disagreement is flagged instead of averaged, and what the demo does and does not model.

## What this is not

This demo is not the research and it reports no research finding. It works on invented answer pairs in memory only, holds no real model output, and reads no file from disk. No paper methods, measurements, or findings are claimed beyond the topic and the identifier above, and all sample pairs are labelled invented. A real evaluation would add the steps this demo does not model, such as collecting live model answers, choosing the key point for each question, and recording reviewer decisions. None of those are modeled here.

## Links

1. LLM eval harness: https://github.com/zaczee77/llm-eval-harness
2. Portfolio: https://nirmeetrao.com
3. GitHub: https://github.com/Zaczee77
4. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
