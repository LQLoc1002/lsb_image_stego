#!/usr/bin/env python3
import argparse
from PIL import Image
import sys

def text_to_bits(text):
    return ''.join(f'{ord(c):08b}' for c in text)

def set_lsb(value, bit):
    return (value & 0b11111110) | int(bit)

def main():
    parser = argparse.ArgumentParser(description="Embed a text message into an RGB PNG using LSB replacement.")
    parser.add_argument("--input", required=True, help="Cover image path, e.g. cover.png")
    parser.add_argument("--message", required=True, help="Message text file, e.g. message.txt")
    parser.add_argument("--output", required=True, help="Output stego image path, e.g. stego.png")
    args = parser.parse_args()

    img = Image.open(args.input).convert("RGB")

    with open(args.message, "r", encoding="utf-8") as f:
        message = f.read().strip()

    bits = text_to_bits(message)

    width, height = img.size
    capacity = width * height * 3

    if len(bits) > capacity:
        print("EMBED_FAIL")
        print(f"Message too large. bits={len(bits)} capacity={capacity}")
        sys.exit(1)

    pixels = list(img.getdata())
    new_pixels = []

    bit_index = 0

    for pixel in pixels:
        r, g, b = pixel
        channels = [r, g, b]

        for i in range(3):
            if bit_index < len(bits):
                channels[i] = set_lsb(channels[i], bits[bit_index])
                bit_index += 1

        new_pixels.append(tuple(channels))

    out = Image.new("RGB", img.size)
    out.putdata(new_pixels)
    out.save(args.output)

    print("EMBED_OK")
    print(f"INPUT={args.input}")
    print(f"MESSAGE_FILE={args.message}")
    print(f"OUTPUT={args.output}")
    print(f"MESSAGE_BYTES={len(message)}")
    print(f"BITS_EMBEDDED={len(bits)}")
    print(f"IMAGE_CAPACITY_BITS={capacity}")

if __name__ == "__main__":
    main()
