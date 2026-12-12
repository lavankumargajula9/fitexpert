# FitExpert · Fashion sizing under return constraints

A runnable Python reference for the sizing decision described in the FitExpert research notes. The public example uses an illustrative chart. Store integrations, customer data and the private deployment are outside this repository.

## Try a borderline fit

From the repository root with Python 3.11 or newer, run these commands. No installation or API key is needed.

```sh
python fitexpert.py 32.5 25.5 35.5 --fabric lace_overlay
python fitexpert.py 32.5 25.5 35.5 --fabric lace_overlay --standard
python -m unittest -v
```

The same measurements produce **SIZE UP · S** under the conservative policy and **SAFE BUY · XS** under the standard policy. Each measurement sits 83.3% of the way through the XS band. Changing the threshold from 85% to 80% changes the recommendation.

## Decision rules

1. Read bust, waist and hips in inches. For garments that run small, add half an inch to each input.
2. Check the ordered chart for an exact match across all three dimensions before allowing stretch.
3. Recommend a larger size only when every dimension fits its range. Send borderline or stretch-only matches without a verified alternative to a stylist. Return FIT RISK when no size qualifies.

The thresholds are illustrative. Tests cover the policy switch, measurement correction, mixed proportions, fabric tolerance, the largest size and invalid input.

## Design notes

The [original algorithm](algorithm_spec.md), [system architecture](system_architecture.md), [QA scenarios](qa_test_scenarios.md) and [paper draft](paper_draft.md) document the research. The executable example adds an explicit REVIEW outcome for ambiguous cases. The research scenarios and production measurements are separate from the automated tests here.

[Lavan Kumar Gajula](https://github.com/lavankumargajula9) · [LinkedIn](https://www.linkedin.com/in/lavan-gajula-a70a7b1a0/)
