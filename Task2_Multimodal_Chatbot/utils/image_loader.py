from PIL import Image


def load_image(image_path):
    """
    Load an image from the given path.
    """
    return Image.open(image_path)