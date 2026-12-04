"""Rule-based summaries for DisasterSense classifier outputs."""


def _find_score(predictions, label):
    for item in predictions or []:
        if str(item.get("label", "")).lower() == label.lower():
            try:
                return float(item.get("score", 0.0))
            except (TypeError, ValueError):
                return None
    return None


def compare_water_and_flooding(predictions):
    return {
        "water_score": _find_score(predictions, "water_any"),
        "flooding_score": _find_score(predictions, "flooding_any"),
    }


def analyze_flood(result):
    predictions = result.get("all_predictions") or result.get("top_predictions") or []
    comparison = compare_water_and_flooding(predictions)
    water_score = comparison["water_score"]
    flooding_score = comparison["flooding_score"]

    if water_score is None or flooding_score is None:
        interpretation = "Water and/or flooding categories were not available in the model output."
    elif water_score >= 0.5 and flooding_score < 0.5:
        interpretation = "Water-related features scored highly, but the flooding category scored lower. Water presence alone does not establish flooding."
    elif flooding_score >= 0.5:
        interpretation = "The flooding category received a relatively high model score. Independent verification is required."
    else:
        interpretation = "Both water presence and flooding received relatively low model scores."

    return {
        "flood_label": result.get("label", "flooding_any"),
        "flood_score": float(result.get("score", flooding_score or 0.0)),
        "water_score": water_score,
        "flooding_score": flooding_score,
        "interpretation": interpretation,
    }


def analyze_wildfire(result):
    predictions = result.get("all_predictions") or result.get("top_predictions") or []
    if not predictions:
        return {
            "category": "unknown",
            "score": 0.0,
            "interpretation": "No wildfire predictions were returned.",
        }

    best = max(predictions, key=lambda item: float(item.get("score", 0.0)))
    category = str(best.get("label", "unknown")).lower()
    score = float(best.get("score", 0.0))

    # Check negatives first: "non-fire" and "no_fire" also contain "fire".
    plain = category.replace("-", "").replace("_", "").replace(" ", "")
    negative = plain.startswith(("no", "non")) or "normal" in plain

    if not negative and "fire" in plain:
        interpretation = "Fire is the highest-scoring model category. Independent verification is required."
    elif not negative and "smoke" in plain:
        interpretation = "Smoke is the highest-scoring model category. Independent verification is required."
    else:
        interpretation = "The highest-scoring category is not labelled fire or smoke. This does not guarantee the absence of wildfire."

    return {
        "category": category,
        "score": score,
        "interpretation": interpretation,
    }


def generate_disaster_summary(flood_result=None, wildfire_result=None):
    summary = {}
    if flood_result is not None:
        summary["flood"] = analyze_flood(flood_result)
    if wildfire_result is not None:
        summary["wildfire"] = analyze_wildfire(wildfire_result)
    return summary
