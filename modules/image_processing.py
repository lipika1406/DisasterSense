"""Image loading and preprocessing."""

from PIL import Image, ImageOps

MAX_SIDE = 1600


def process_satellite_image(uploaded_file):
    """Load an image as RGB, fix its orientation and cap its size.

    The aspect ratio is kept; each model's processor does its own resizing.
    """
    image = Image.open(uploaded_file)
    image = ImageOps.exif_transpose(image).convert("RGB")
    image.thumbnail((MAX_SIDE, MAX_SIDE))
    return image
