import os
import tempfile
import streamlit as st
from google import genai

MODEL_NAME = "gemini-3.5-flash-lite"

LANGUAGES = {
    "සිංහල (Sinhala)": "Sinhala",
    "English": "English",
    "தமிழ் (Tamil)": "Tamil",
}

SUMMARY_FORMATS = {
    "Sinhala": (
        "- **කෙටි හැඳින්වීම:** (වාක්‍ය 2-3 කින් මුළු ලේඛනයේ අදහස)\n"
        "- **ප්‍රධාන කරුණු:** (වැදගත් තොරතුරු Bullet points ලෙස)"
    ),
    "English": (
        "- **Brief Overview:** (2-3 sentences summarizing the whole document)\n"
        "- **Key Points:** (Important information as bullet points)"
    ),
    "Tamil": (
        "- **சுருக்கமான அறிமுகம்:** (முழு ஆவணத்தின் கருத்தை 2-3 வாக்கியங்களில்)\n"
        "- **முக்கிய குறிப்புகள்:** (முக்கியமான தகவல்களை புள்ளிவிவரங்களாக / Bullet points)"
    ),
}


def build_prompt(task: str, language: str) -> str:
    """Build the Gemini prompt for either summarizing or translating in the chosen language."""
    if task == "Summarize":
        fmt = SUMMARY_FORMATS[language]
        return (
            f"Analyze this PDF document carefully and provide a clear summary strictly in {language}.\n\n"
            f"Format:\n{fmt}"
        )

    return (
        f"Translate the entire content of this PDF document accurately and naturally into {language}.\n"
        "Preserve the original structure, headings, lists, and meaning without omitting any details."
    )


def process_pdf(uploaded_file, api_key: str, task: str, language: str) -> str:
    """Upload the PDF to Gemini, run the requested task, and clean up temporary files."""
    client = genai.Client(api_key=api_key)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name

    uploaded_pdf = None
    try:
        uploaded_pdf = client.files.upload(file=tmp_path)
        prompt = build_prompt(task, language)
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=[uploaded_pdf, prompt],
        )
        return response.text
    finally:
        if uploaded_pdf is not None:
            try:
                client.files.delete(name=uploaded_pdf.name)
            except Exception:
                pass
        if os.path.exists(tmp_path):
            os.remove(tmp_path)


st.set_page_config(page_title="Smart PDF Summarizer & Translator", layout="centered")
st.title("📄 PDF Summarizer & Translator")

with st.sidebar:
    st.header("සැකසුම් (Settings)")
    api_key = st.text_input("Gemini API Key එක ඇතුළත් කරන්න", type="password")

uploaded_file = st.file_uploader("PDF ගොනුව මෙතැනට Upload කරන්න", type=["pdf"])

if uploaded_file is not None:
    task_choice = st.radio(
        "ඔබට කිරීමට අවශ්‍ය කුමක්ද? (Select Action)",
        options=["Summarize", "Translate"],
        format_func=lambda x: "Summarize (සාරාංශගත කරන්න)" if x == "Summarize" else "Translate (පරිවර්තනය කරන්න)",
        horizontal=True,
    )

    lang_prompt = (
        "සාරාංශය කුමන භාෂාවෙන් අවශ්‍යද? (Summary Language)"
        if task_choice == "Summarize"
        else "කුමන භාෂාවට පරිවර්තනය කළ යුතුද? (Target Language)"
    )
    selected_lang_label = st.selectbox(lang_prompt, options=list(LANGUAGES.keys()))
    target_language = LANGUAGES[selected_lang_label]

    if not api_key:
        st.warning("ඉදිරියට යාමට වම් පස Settings වෙතින් Gemini API Key එක ඇතුළත් කරන්න.")
    else:
        button_label = "සංක්ෂිප්ත කරන්න (Summarize)" if task_choice == "Summarize" else "පරිවර්තනය කරන්න (Translate)"
        if st.button(button_label, type="primary"):
            with st.spinner("PDF එක සකසමින් පවතී, සුළු මොහොතක් රැඳී සිටින්න..."):
                try:
                    output_text = process_pdf(uploaded_file, api_key, task_choice, target_language)
                    st.success("සාර්ථකයි!")
                    heading = "සංක්ෂිප්තය (Summary)" if task_choice == "Summarize" else "පරිවර්තනය (Translation)"
                    st.markdown(f"### {heading} — {selected_lang_label}")
                    st.markdown(output_text)
                    st.download_button(
                        label="ප්‍රතිඵලය Download කරන්න (.txt)",
                        data=output_text,
                        file_name=f"{task_choice.lower()}_{target_language.lower()}.txt",
                        mime="text/plain",
                    )
                except Exception as e:
                    st.error(f"දෝෂයක් සිදු විය: {e}")
