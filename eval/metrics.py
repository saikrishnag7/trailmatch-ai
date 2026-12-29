import os
from datetime import date

import ir_measures
import pandas as pd
from ir_measures import nDCG, P, R

METRICS = [nDCG@10, P(rel=2)@10, R(rel=2)@1000]
RESULTS_PATH = os.path.join(os.path.dirname(__file__), "..", "results.csv")


def evaluate(run, qrels):
    """Score a run (query_id, doc_id, score) against qrels. Returns {metric_name: value}."""
    scores = ir_measures.calc_aggregate(METRICS, qrels, run)
    # : return a dict where keys are str(metric) and values are rounded to 4 decimals
    #   hint: the dict comprehension you used in Cell 7
    dictor1 = {}
    for i in METRICS:
        dictor1[str(i)] = round(scores[i] ,4)
    
    
    return dictor1


def save_result(pipeline, settings, dataset, scores):
    """Append one experiment's scores as a new row in results.csv."""
    row = {
        "date": date.today().isoformat(),
        "pipeline": pipeline,
        "settings": settings,
        "dataset": dataset,
        **scores,
    }
     # append `row` to RESULTS_PATH, writing the header only if the file doesn't exist yet
    #   hint: the same to_csv line as Cell 7, but using RESULTS_PATH
    pd.DataFrame([row]).to_csv(RESULTS_PATH, mode="a", header=not os.path.exists(RESULTS_PATH), index=False)