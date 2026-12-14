def analyze_indicator(scenario):
    """
    Deterministic demonstration scoring.
    This is NOT a production detection model and does not establish that an event is malicious.
    """
    score = int(scenario["base_score"])
    score = max(0, min(100, score))

    if score >= 70:
        level = "high"
    elif score >= 35:
        level = "medium"
    else:
        level = "low"

    return {
        "score": score,
        "level": level,
        "reasons_ar": scenario["reasons_ar"],
        "reasons_en": scenario["reasons_en"],
        "recommendation_ar": scenario["recommendation_ar"],
        "recommendation_en": scenario["recommendation_en"],
    }
