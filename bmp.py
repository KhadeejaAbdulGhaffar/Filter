from dataclasses import dataclass

# Type aliases (optional, mostly for readability)
BYTE = int
WORD = int
DWORD = int
LONG = int


# Equivalent of BITMAPFILEHEADER
@dataclass
class BITMAPFILEHEADER:
    bfType: WORD
    bfSize: DWORD
    bfReserved1: WORD
    bfReserved2: WORD
    bfOffBits: DWORD


# Equivalent of BITMAPINFOHEADER
@dataclass
class BITMAPINFOHEADER:
    biSize: DWORD
    biWidth: LONG
    biHeight: LONG
    biPlanes: WORD
    biBitCount: WORD
    biCompression: DWORD
    biSizeImage: DWORD
    biXPelsPerMeter: LONG
    biYPelsPerMeter: LONG
    biClrUsed: DWORD
    biClrImportant: DWORD


# Equivalent of RGBTRIPLE
@dataclass
class RGBTRIPLE:
    rgbtBlue: BYTE
    rgbtGreen: BYTE
    rgbtRed: BYTE