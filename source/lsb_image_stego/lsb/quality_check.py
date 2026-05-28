#!/usr/bin/env python3
import argparse
from PIL import Image
import os
import sys

def main():
    parser = argparse.ArgumentParser(description="Check stego image quality/format.")
    parser.add_argument("--reference", default="cover.png", help="Reference image")
    parser.add_argument("--input", required=True, help="Stego image")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print("QUALITY_FAIL")
        print("missing input image")
        sys.exit(1)

    try:
        ref = Image.open(args.reference)
        img = Image.open(args.input)
        img.verify()
    except Exception as e:
        print("QUALITY_FAIL")
        print(f"error={e}")
        sys.exit(1)

    ref = Image.open(args.reference).convert("RGB")
    img = Image.open(args.input).convert("RGB")

    print(f"REFERENCE={args.reference}")
    print(f"INPUT={args.input}")
    print(f"REFERENCE_FORMAT={Image.open(args.reference).format}")
    print(f"INPUT_FORMAT={Image.open(args.input).format}")
    print(f"REFERENCE_MODE={ref.mode}")
    print(f"INPUT_MODE={img.mode}")
    print(f"REFERENCE_SIZE={ref.size}")
    print(f"INPUT_SIZE={img.size}")

    if ref.size == img.size and img.mode == "RGB":
        print("QUALITY_OK")
    else:
        print("QUALITY_FAIL")

if __name__ == "__main__":
    main()
