from bmp import RGBTRIPLE
from copy import deepcopy


# Convert image to grayscale
def grayscale(height, width, pixels):
    for y in range(height):
        for x in range(width):

            r, g, b = pixels[x, y]

            avg = round((r + g + b) / 3)

            pixels[x, y] = (avg, avg, avg)


# Convert image to sepia
def sepia(height, width, pixels):

    for y in range(height):
        for x in range(width):

            r, g, b = pixels[x, y]

            sepiaRed = round(.393 * r + .769 * g + .189 * b)
            sepiaGreen = round(.349 * r + .686 * g + .168 * b)
            sepiaBlue = round(.272 * r + .534 * g + .131 * b)

            # Clamp values to 255
            sepiaRed = min(sepiaRed, 255)
            sepiaGreen = min(sepiaGreen, 255)
            sepiaBlue = min(sepiaBlue, 255)

            pixels[x, y] = (sepiaRed, sepiaGreen, sepiaBlue)


# Reflect image horizontally
def reflect(height, width, pixels):

    for y in range(height):

        for x in range(width // 2):

            opposite = width - 1 - x

            left = pixels[x, y]
            right = pixels[opposite, y]

            pixels[x, y] = right
            pixels[opposite, y] = left


def blur(height, width, pixels, image):

    # Make a copy of original image
    original = image.copy().load()

    for y in range(height):
        for x in range(width):

            total_r = 0
            total_g = 0
            total_b = 0
            count = 0

            # Loop through neighboring pixels
            for dy in [-1, 0, 1]:
                for dx in [-1, 0, 1]:

                    nx = x + dx
                    ny = y + dy

                    # Check bounds
                    if 0 <= nx < width and 0 <= ny < height:

                        r, g, b = original[nx, ny]

                        total_r += r
                        total_g += g
                        total_b += b

                        count += 1

            # Average colors
            avg_r = round(total_r / count)
            avg_g = round(total_g / count)
            avg_b = round(total_b / count)

            pixels[x, y] = (avg_r, avg_g, avg_b)