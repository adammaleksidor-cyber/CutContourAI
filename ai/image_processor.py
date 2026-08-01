from ai.segmentation import Segmentation


class ImageProcessor:

    def __init__(self):

        self.segmentation = Segmentation()

    def detect(self, image_path):

        return self.segmentation.detect(image_path)