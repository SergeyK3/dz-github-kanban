from prompts import load_prompts
from image_reader import OrgStructureReader


def main(image_path):
    prompts = load_prompts()
    reader = OrgStructureReader(prompts)
    blocks = reader.detect_blocks(image_path)
    results = reader.read_blocks(image_path, blocks)
    for res in results:
        print(f"Block: {res['block']}\nText: {res['text']}\n")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python main.py <image_path>")
    else:
        main(sys.argv[1])
