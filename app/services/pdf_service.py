import re
import pymupdf
from pathlib import Path
from app.utils.text_cleaner import clean_text

def extract_pdf_text(file_path:str):

    pdf = pymupdf.open(file_path)

    pages = []

    try:
      for page_number, page in enumerate(pdf,start=1):

        text = page.get_text("text")
        extracted_text = re.sub(
                r"\n\s*\d+\s*$",
                "",
                text
            )

        
        cleaned_text = clean_text(extracted_text)

        if cleaned_text:
            pages.append({
            "page_number":page_number,
            "content": cleaned_text
            })

        # print(pages)

    finally:
       pdf.close()

    return pages




# extract_pdf_text("/home/amit/Desktop/learning/intel_doc/upload/dac6568f-5c2d-47ae-89d6-c21402038b34.pdf")