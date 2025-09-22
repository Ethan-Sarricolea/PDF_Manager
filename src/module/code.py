import pdfplumber
from PIL import Image

def pdf_to_image():
    pdf_path = "docs/file.pdf"

    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            im = page.to_image(resolution=150)
            im.save(f"docs/pagina_{i+1}.png")
