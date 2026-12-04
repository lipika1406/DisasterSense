"""Flood-related classification of aerial imagery (LADI-v2)."""

from functools import lru_cache

from PIL import Image
from transformers import pipeline

MODEL_ID = "MITLL/LADI-v2-classifier-small"


@lru_cache(maxsize=1)
def load_classifier():
    return pipeline("image-classification", model=MODEL_ID)


def detect_flood(image):
    """Score aerial imagery against every LADI-v2 label."""
    if not isinstance(image, Image.Image):
        image = Image.fromarray(image)
    image = image.convert("RGB")

    # LADI-v2 is multi-label: each label needs its own sigmoid score.
    # top_k=100 returns all labels (the pipeline caps it at the label count).
    results = load_classifier()(image, top_k=100, function_to_apply="sigmoid")

    flood = next((r for r in results if r["label"] == "flooding_any"), None)
    if flood is None:
        raise ValueError("The model output has no 'flooding_any' label.")

    return {
        "label": flood["label"],
        "score": flood["score"],
        "top_predictions": results[:5],
        "all_predictions": results,
    }
