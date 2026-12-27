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