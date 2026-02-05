import pdfplumber

def extract_text_from_pdf(file):
    text = ""

    try:
        # Reset file pointer to beginning
        file.seek(0)
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        # If pdfplumber fails, return error message
        return f"Error extracting text from PDF: {str(e)}"

    return text.strip()
