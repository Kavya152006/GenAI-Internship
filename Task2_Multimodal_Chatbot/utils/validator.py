import os


def validate_image(image_path):
    """
    Validate whether the image exists and has a supported extension.
    """
    if not os.path.exists(image_path):
        return False, "Image file not found."

    valid_extensions = (".jpg", ".jpeg", ".png", ".bmp", ".webp")

    if not image_path.lower().endswith(valid_extensions):
        return False, "Unsupported image format."

    return True, "Valid image."