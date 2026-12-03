import os
from google import genai
from pypdf import PdfReader

#read the extract  pdf_text
def extract_pdf_text(pdf_path):
    try:
        reader=PdfReader(pdf_path)
        full_text=""
        for page in reader.pages:
            text=page.extract_text()
            if text:
                full_text += text + "\n"
        return full_text
    except Exception as e:
        print("Error reading pdf: {e}")
        return None

def summarize_text(text_to_summarize,api_key):
    client = genai.Client(api_key=api_key)

    prompt= f"""
       You are an expert assistant. Please summarize the following document text clearly in English.
         Format:
         - **Brief Overview:** (2-3 sentences summary)
         - **Key Points:** (Bullet points of important information)
    
         Document Content:
         ---
         {text_to_summarize} 
     """
    print("\n just wait few seconds summarize processing...")
    responce = client.models.generate_content(
        model="gemini-3.5-flash-lite", contents=prompt
    )
    return responce.text

def main():
    print("\n======SMART PDF TEXT SUMMARIZER======\n")
    api_key=input("Enter your API_key: ").strip()

    pdf_path = input("Enter the pdf path: ").strip()
    pdf_path = pdf_path.strip("'\'")

    if not os.path.exists(pdf_path):
        print("There is no pdf file at this path,check the name again")
        return

    print("\n reding the pdf text....")
    pdf_text=extract_pdf_text(pdf_path)

    if pdf_text and pdf_text.strip():
        print(f"read the text!,(there is an ~{len(pdf_text.split())})")

        summary_result = summarize_text(pdf_text,api_key)

        print("\n Summary output :\n")
        print(summary_result)
    else:
        print("Unable to read pdf")
if __name__=="__main__":
    main()