import json
import sys
from dataclasses import asdict
from pathlib import Path

import requests

sys.path.append(str(Path(__file__).resolve().parent.parent))
from src.trials import from_ctgov

URL = "https://clinicaltrials.gov/api/v2/studies"
CONDITIONS = ["glioma", "type 2 diabetes", "breast cancer", "asthma", "hypertension"]

trials = []
for condition in CONDITIONS:
    params = {"query.cond": condition, "filter.overallStatus": "RECRUITING", "pageSize": 50}
    response = requests.get(URL, params=params, timeout=30)
    response.raise_for_status()   # stop with a clear error if the API returns 4xx/5xx
    # convert every study in response.json()["studies"] with from_ctgov
    #       and add them to the `trials` list  (hint: trials.extend([... for s in ...]))
    trials.extend(from_ctgov(s) for s in response.json()["studies"])

out = Path(__file__).resolve().parent.parent / "app" / "sample_trials.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps([asdict(t) for t in trials], indent=2))
print(f"Saved {len(trials)} trials to {out}")