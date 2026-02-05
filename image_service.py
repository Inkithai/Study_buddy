import pytesseract
from PIL import Image
import io
import platform
import os

def extract_text_from_image(file):
    """
    Extract text from image using Pillow + Tesseract
    Railway-safe (no OpenCV, no Windows paths)
    """
    try:
        # On Windows, we need to explicitly set the tesseract cmd path
        if platform.system() == "Windows":
            # Set the tesseract cmd path for Windows
            pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        
        # Reset file pointer to beginning
        file.seek(0)
        image = Image.open(file).convert("L")  # grayscale
        text = pytesseract.image_to_string(
            image,
            config="--psm 6"
        )
        return text.strip()
    except pytesseract.pytesseract.TesseractNotFoundError:
        # Tesseract not found in PATH
        return "Tesseract OCR is not installed or not in your PATH. Install Tesseract from https://github.com/tesseract-ocr/tesseract to enable image text extraction."
    except Exception as e:
        return f"Error processing image: {str(e)}"