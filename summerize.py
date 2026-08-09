import os
from pypdf import PdfReader

def extract_text_from_pdf(pdf_path):
    try:
        reader = PdfReader(pdf_path)
        full_text=""

        print(f"NO of Total Pages in PDF: {len(reader.pages)}\n")

        for index,page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                full_text += f"\n--- page{index + 1} ---\n" +text

        return full_text
    except Exception as e:
        print(f"Error :{e}")
        return None

if __name__ == "__main__":
    file_name = input("Enter the  pdf Name: ").strip()
    file_name = file_name.strip("'\'")

    if os.path.exists(file_name):
        print("\n reading the PDF just wait seconds...\n")
        extracted_text=extract_text_from_pdf(file_name)

        print("=" * 40)
        print("\nEXTRACTED TEXT:\n")
        print("=" * 40)
        print(extracted_text)
    else:
        print("There is no matching pdf!! Check the File Name..")