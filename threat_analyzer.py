

def analyze_indicator(scenario):
    """
    BANK-SENTINEL ANSI 1.1

    Explainable demonstration assessment.
    Synthetic data only.
    Not a production banking detection system.
    """

    # ---------------------------------
    # 1. Original risk scoring
    # ---------------------------------

    score = int(scenario.get("base_score", 0))
    score = max(0, min(100, score))

    if score >= 70:
        level = "high"
    elif score >= 35:
        level = "medium"
    else:
        level = "low"

    # ---------------------------------
    # 2. Source reliability
    # ---------------------------------

    source_reliability = scenario.get(
        "source_reliability",
        None
    )

    if source_reliability is None:
        source_reliability = 50
        source_status = "unknown"
    else:
        source_reliability = max(
            0,
            min(100, int(source_reliability))
        )

        if source_reliability >= 80:
            source_status = "high"
        elif source_reliability >= 50:
            source_status = "medium"
        else:
            source_status = "low"

    # ---------------------------------
    # 3. Internal evidence assessment
    # ---------------------------------

    internal_evidence = bool(
        scenario.get("internal_evidence", False)
    )

    external_indicator = bool(
        scenario.get("external_indicator", True)
    )

    independent_sources = max(
        0,
        int(scenario.get("independent_sources", 1))
    )

    # ---------------------------------
    # 4. Confidence assessment
    # ---------------------------------

    confidence = 0

    confidence += int(source_reliability * 0.4)

    if internal_evidence:
        confidence += 25

    if external_indicator:
        confidence += 15

    if independent_sources >= 2:
        confidence += 20

    confidence = max(0, min(100, confidence))

    # ---------------------------------
    # 5. Explainable confidence factors
    # ---------------------------------

    confidence_reasons_ar = []
    confidence_reasons_en = []

    if source_status == "high":
        confidence_reasons_ar.append(
            "موثوقية المصدر مرتفعة وفق بيانات السيناريو."
        )
        confidence_reasons_en.append(
            "Source reliability is high according to scenario data."
        )

    elif source_status == "medium":
        confidence_reasons_ar.append(
            "موثوقية المصدر متوسطة وتحتاج إلى تحقق إضافي."
        )
        confidence_reasons_en.append(
            "Source reliability is moderate and needs further verification."
        )

    elif source_status == "low":
        confidence_reasons_ar.append(
            "موثوقية المصدر منخفضة."
        )
        confidence_reasons_en.append(
            "Source reliability is low."
        )

    else:
        confidence_reasons_ar.append(
            "موثوقية المصدر غير محددة في بيانات السيناريو."
        )
        confidence_reasons_en.append(
            "Source reliability is not specified in the scenario."
        )

    if internal_evidence:
        confidence_reasons_ar.append(
            "توجد أدلة داخلية داعمة ضمن بيانات المحاكاة."
        )
        confidence_reasons_en.append(
            "Supporting internal evidence exists in the simulation."
        )
    else:
        confidence_reasons_ar.append(
            "لا توجد أدلة داخلية داعمة محددة."
        )
        confidence_reasons_en.append(
            "No supporting internal evidence is specified."
        )

    if independent_sources >= 2:
        confidence_reasons_ar.append(
            "توجد مصادر مستقلة متعددة في بيانات السيناريو."
        )
        confidence_reasons_en.append(
            "Multiple independent sources are specified in the scenario."
        )
    else:
        confidence_reasons_ar.append(
            "لا تتوفر مصادر مستقلة متعددة للتحقق."
        )
        confidence_reasons_en.append(
            "Multiple independent verification sources are not available."
        )

    # ---------------------------------
    # 6. Return compatible result
    # ---------------------------------

    return {
        # Existing fields: preserved for app.py
        "score": score,
        "level": level,

        "reasons_ar": scenario.get("reasons_ar", []),
        "reasons_en": scenario.get("reasons_en", []),

        "recommendation_ar": scenario.get(
            "recommendation_ar",
            "مراجعة المعلومات والتحقق منها قبل اتخاذ أي إجراء."
        ),

        "recommendation_en": scenario.get(
            "recommendation_en",
            "Review and verify information before taking action."
        ),

        # New ANSI 1.1 fields
        "source_reliability": source_reliability,
        "source_status": source_status,

        "confidence_score": confidence,

        "internal_evidence": internal_evidence,
        "external_indicator": external_indicator,
        "independent_sources": independent_sources,

        "confidence_reasons_ar": confidence_reasons_ar,
        "confidence_reasons_en": confidence_reasons_en,

        "assessment_type": "synthetic_demonstration",
        "human_review_required": True
    }
