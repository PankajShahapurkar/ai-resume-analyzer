import PyPDF2

def extract_text_from_pdf(pdf_file):
    text = ""

    pdf = PyPDF2.PdfReader(pdf_file)

    for page in pdf.pages:
        text += page.extract_text()

    return text