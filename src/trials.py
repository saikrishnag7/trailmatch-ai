import re


def clean_text(text):
    """Turn messy whitespace (newlines, tabs, repeated spaces) into single spaces."""
    if not text:          # handles None and "" (empty fields exist, as we saw!)
        return ""
    text =  re.sub(r"\s+", " ", text) 
    text = text.strip()
    return text


def build_search_text(trial):
    """Combine the useful fields of one trial into a single clean text for search."""
    parts = [
        clean_text(trial.title),
        clean_text(trial.condition),   # empty for TREC trials, filled for live ones
        clean_text(trial.summary),
        clean_text(trial.eligibility)
        # TODO 3: also add the cleaned eligibility text
    ]
    # Join the non-empty parts with " | " so we can still see where each part starts
    return " | ".join(p for p in parts if p)

from dataclasses import dataclass, field


@dataclass
class Trial:
    nct_id: str
    title: str
    conditions: list = field(default_factory=list)   # empty list by default
    summary: str = ""
    eligibility: str = ""
    min_age: float | None = None    # in years; None = no limit / unknown
    max_age: float | None = None
    sex: str = "ALL"                # "ALL", "MALE" or "FEMALE"
    source: str = ""                # "trec" or "ctgov"


def parse_age(text):
    """Turn '18 Years' -> 18.0, '6 Months' -> 0.5, missing -> None."""
    if not text:
        return None
    match = re.match(r"(\d+)\s*(\w+)", text)   # a number, then a word
    if not match:
        return None
    number = float(match.group(1))
    unit = match.group(2).lower()
    if unit.startswith("year"):
        return number
    # if the unit starts with "month", return number / 12
    if unit.startswith("month"):
        return number/12
    #if it starts with "week", return number / 52
    if unit.startswith("week"):
        return number/52
    return None


def from_trec(doc):
    """Convert one TREC record into a Trial."""
    return Trial(
        nct_id=doc.doc_id,
        title=clean_text(doc.title),
        summary=clean_text(doc.summary),
        eligibility=clean_text(doc.eligibility),
        source="trec",
        # TREC records here have no age/sex fields, so the defaults stay
    )


def from_ctgov(study):
    """Convert one study from the ClinicalTrials.gov API into a Trial."""
    p = study["protocolSection"]
    ident = p["identificationModule"]
    elig = p.get("eligibilityModule", {})
    return Trial(
        nct_id=ident["nctId"],
        title=clean_text(ident.get("briefTitle")),
        conditions=p.get("conditionsModule", {}).get("conditions", []),
        summary=clean_text(p.get("descriptionModule", {}).get("briefSummary")),
        eligibility=clean_text(elig.get("eligibilityCriteria")),
        # min_age and max_age, using parse_age on "minimumAge" / "maximumAge"
        min_age=parse_age(elig.get("minimumAge")),
        max_age=parse_age(elig.get("maximumAge")),
        sex=elig.get("sex", "ALL"),

        source="ctgov",
    )