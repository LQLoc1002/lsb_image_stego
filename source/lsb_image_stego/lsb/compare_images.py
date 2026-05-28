#!/usr/bin/env python3
import argparse
from PIL import Image
import sys

def main():
    parser = argparse.ArgumentParser(description="Compare cover and stego images.")
    parser.add_argument("--cover", required=True, help="Cover image path")
    parser.add_argument("--stego", required=True, help="Stego image path")
    parser.add_argument("--output", default="compare.txt", help="Comparison output file")
    args = parser.parse_args()

    cover = Image.open(args.cover).convert("RGB")
    stego = Image.open(args.stego).convert("RGB")

    if cover.size != stego.size:
        print("COMPARE_FAIL")
        print("Image sizes differ")
        sys.exit(1)

    cover_pixels = list(cover.getdata())
    stego_pixels = list(stego.getdata())

    changed_channels = 0
    changed_pixels = 0
    total_abs_diff = 0
    max_channel_diff = 0

    for cp, sp in zip(cover_pixels, stego_pixels):
        pixel_changed = False
        for c, s in zip(cp, sp):
            diff = abs(c - s)
            if diff != 0:
                changed_channels += 1
                pixel_changed = True
            total_abs_diff += diff
            if diff > max_channel_diff:
                max_channel_diff = diff
        if pixel_changed:
            changed_pixels += 1

    total_channels = len(cover_pixels) * 3
    avg_abs_diff = total_abs_diff / total_channels

    lines = [
        f"COVER={args.cover}",
        f"STEGO={args.stego}",
        f"IMAGE_SIZE={cover.size[0]}x{cover.size[1]}",
        f"CHANGED_PIXELS={changed_pixels}",
        f"CHANGED_CHANNELS={changed_channels}",
        f"MAX_CHANNEL_DIFF={max_channel_diff}",
        f"AVG_ABS_DIFF={avg_abs_diff:.6f}",
    ]

    if max_channel_diff <= 1 and changed_channels > 0:
        lines.append("COMPARE_OK")
    else:
        lines.append("COMPARE_FAIL")

    with open(args.output, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")

    for line in lines:
        print(line)

if __name__ == "__main__":
    main()
