from dolphin import Dolphin
from PIL import Image

class OrgStructureReader:
    def __init__(self, prompts):
        self.prompts = prompts
        self.dolphin = Dolphin()  # инициализация Dolphin

    def detect_blocks(self, image_path):
        image = Image.open(image_path)
        # Используем Dolphin для детекции блоков
        blocks = self.dolphin.detect_blocks(image, prompt=self.prompts["block_detection"])
        return blocks

    def read_blocks(self, image_path, blocks):
        image = Image.open(image_path)
        results = []
        for block in blocks:
            text = self.dolphin.ocr_block(image, block, prompt=self.prompts["ocr_instruction"])
            results.append({"block": block, "text": text})
        return results
