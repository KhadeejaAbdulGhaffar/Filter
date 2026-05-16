from PIL import Image
from helpers import grayscale, sepia, reflect, blur
import sys


def main():

    if len(sys.argv) != 4:
        print("Usage: python filter.py [g|s|r|b] infile outfile")
        return

    filter_flag = sys.argv[1]
    infile = sys.argv[2]
    outfile = sys.argv[3]

    # Open image
    image = Image.open(infile)

    # Convert to RGB
    image = image.convert("RGB")

    # Convert image into pixel access object
    pixels = image.load()

    width, height = image.size

    # Apply filter
    if filter_flag == "g":
        grayscale(height, width, pixels)

    elif filter_flag == "s":
        sepia(height, width, pixels)

    elif filter_flag == "r":
        reflect(height, width, pixels)

    elif filter_flag == "b":
        blur(height, width, pixels, image)

    # Save output
    image.save(outfile)

    print("Done!")


if __name__ == "__main__":
    main()