import streamlit as st
from google import genai
import tempfile
import os

st.set_page_config(page_title="Smart PDF Summarizer", layout="centered")
st.title("📄 සිංහල සහ English PDF Summarizer")

with st.sidebar:
    st.header("සැකසුම් (Settings)")
    api_key = st.text_input("Gemini API Key එක ඇතුළත් කරන්න", type="password")

uploaded_file = st.file_uploader("PDF ගොනුව මෙතැනට Upload කරන්න", type=["pdf"])

def summarize_pdf_directly(uploaded_file, api_key):
    client = genai.Client(api_key=api_key)
    
    # Upload කළ PDF එක තාවකාලිකව Save කර ගැනීම
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name

    try:
        # Gemini API එකට කෙළින්ම PDF ගොනුව Upload කිරීම (pypdf අවශ්‍ය නැත)
        uploaded_pdf = client.files.upload(file=tmp_path)

        # සිංහලෙන් Summary එක ඉල්ලන Prompt එක
        prompt = """
        මෙම PDF ලේඛනය හොඳින් අධ්‍යයනය කර එහි සාරාංශය (Summary) සිංහලෙන් ලබා දෙන්න.
        
        ආකෘතිය (Format):
        - **කෙටි හැඳින්වීම:** (වාක්‍ය 2-3 කින් මුළු ලේඛනයේ අදහස)
        - **ප්‍රධාන කරුණු:** (වැදගත් තොරතුරු Bullet points ලෙස)
        """

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=[uploaded_pdf, prompt]
        )
        return response.text
    finally:
        # තාවකාලික File එක Delete කිරීම
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

if uploaded_file and api_key:
    if st.button("සංක්ෂිප්ත කරන්න (Summarize)", type="primary"):
        with st.spinner("PDF එක සකසමින් පවතී, සුළු මොහොතක් රැඳී සිටින්න..."):
            try:
                summary = summarize_pdf_directly(uploaded_file, api_key)
                st.success("සාර්ථකයි!")
                st.markdown("### සංක්ෂිප්තය (Summary)")
                st.markdown(summary)
            except Exception as e:
                st.error(f"දෝෂයක් සිදු විය: {e}")