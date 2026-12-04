"""Fire / smoke / normal image classification."""

from functools import lru_cache

from PIL import Image
from transformers import pipeline

MODEL_ID = "24f2000010/fire-detection-siglip2"


@lru_cache(maxsize=1)
def load_wildfire_model():
    return pipeline("image-classification", model=MODEL_ID)


def detect_wildfire(image):
    """Classify an image for fire, smoke or normal conditions."""
    if not isinstance(image, Image.Image):
        image = Image.fromarray(image)
    image = image.convert("RGB")

    results = load_wildfire_model()(image, top_k=100)

    return {"top_predictions": results, "all_predictions": results}
