# Demo: paired prompt consistency check

A small reference demo of the consistency check: each pair carries an identifier and two answer variants, intake rejects incomplete or repeated pairs, accepted pairs are compared, and pairs whose answers disagree are flagged for review by a person.

## How to run it

From the repository root, or from this folder:

```
python3 demo/consistency_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 10 invented pairs into the consistency check.
2. It accepts 7 pairs and rejects 3 at intake, for a duplicate item, a missing identifier, and a missing variant.
3. It compares each accepted pair after simple normalizing of case and spacing.
4. It reports 4 pairs consistent and 3 pairs flagged for review, with the result printed for each pair.
5. All of its built in checks pass.

## What it printed when it was tested

Pairs received 10, pairs accepted 7, consistent 4, and flagged for review 3. Rejection reasons were duplicate item, missing identifier, and missing variant. P001, P002, P004, and P006 were consistent, and P003, P005, and P007 were flagged for review because their answers disagree. All checks passed.

## What the sample data is

Every pair identifier and answer line in `consistency_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real model output, a real evaluation set, or a research finding. A real evaluation would add collecting live model answers, choosing the key point for each question, and recording reviewer decisions. None of that is modeled here, and the demo calls no network and reads no file from disk.

## Files

1. `consistency_demo.py`: the demo. The consistency check class, the intake rules, the comparison, the sample pairs, and the built in assertions.
2. `README.md`: this file.
