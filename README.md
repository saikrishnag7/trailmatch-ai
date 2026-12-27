# TrialMatch AI

Matches patients to clinical trials using a multi-model retrieval pipeline, and explains each match criterion by criterion. Work in progress.

## Data

**Sources**
- **TREC 2021 Clinical Trials benchmark:** 75 patient descriptions, 35,832 expert judgments, 26,162 judged trials. Used as the answer key for evaluation.
- **ClinicalTrials.gov API v2:** live trials that are recruiting now. Used by the live app.

**Findings from exploration**
- **Imbalanced labels:** 68% of judgments are *not relevant*, 17% *excluded* and 16% *eligible*. Plain accuracy would be misleading, so evaluation uses ranking metrics (NDCG@10).
- **Excluded ≈ eligible:** almost as many trials match the patient's topic but are blocked by a rule as are truly eligible. Telling them apart is the core difficulty, and the reason for a reranker that reads criteria.
- **Missing data:** the `condition` field is empty for all 26,162 TREC trials, so disease information comes from the title, summary and eligibility text instead.
- **Long criteria:** eligibility text has a median of 1,149 characters but reaches 21,270; about a quarter exceed 2,400. Transformer rerankers read roughly 2,000 characters, so long criteria will be split into individual rules.
- **Label noise:** Patient 1 had prior CPT-11 (a topoisomerase I inhibitor) yet is marked eligible for a trial excluding topoisomerase I inhibitors. Benchmark labels contain human error, so results are checked by error analysis, not scores alone.
- **Format differences:** live trials store age as text ("18 Years") and conditions as a list, while TREC records have neither.

**Design decision**
- Both sources are converted into one shared `Trial` format (`src/trials.py`), with age parsed into years, so search, models and the API never need to know where a trial came from.