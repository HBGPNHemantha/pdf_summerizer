# Smart PDF Summarizer

A Python project for extracting text from PDF files and generating AI-powered summaries using the Google Gemini API (`google-genai`). It includes both command-line scripts and a Streamlit web interface.

## Project Files

- **`read.py`** — Command-line PDF text extractor. Reads a PDF file using `pypdf`, displays the total page count, and prints all extracted text page by page.
- **`summarizer.py`** — Command-line PDF summarizer (no UI). Extracts text from a PDF using `pypdf` and summarizes it in English (**Brief Overview** and **Key Points**) using Gemini (`gemini-3.5-flash-lite`).
- **`with_ui.py`** — Web UI built with Streamlit. Lets you upload a PDF file, choose between **Summarize** or **Translate**, select the output language (**Sinhala**, **English**, or **Tamil**), and send it directly to the Gemini API (`gemini-3.5-flash-lite`) without needing `pypdf`. Includes a `.txt` download button for the generated output.
- **`sample.pdf`** — Sample PDF file included for testing.

## Prerequisites

- Python 3.9+
- A Google Gemini API key

Install the required packages:

```bash
pip install -r requirements.txt
```

## Usage

### 1. Extract PDF Text (`read.py`)

Run in the terminal and enter the PDF file name or path (e.g., `sample.pdf`):

```bash
python read.py
```

### 2. Summarize a PDF via CLI (`summarizer.py`)

Run in the terminal, then enter your Gemini API key and the PDF file path when prompted:

```bash
python summarizer.py
```

### 3. Summarize a PDF with the Web UI (`with_ui.py`)

Launch the Streamlit app:

```bash
streamlit run with_ui.py
```

1. Enter your **Gemini API Key** in the left sidebar under **Settings**.
2. Upload or drag and drop your PDF file into the uploader.
3. Choose **Summarize** or **Translate**, then select your preferred output language (**Sinhala**, **English**, or **Tamil**).
4. Click the action button to generate and optionally download the result.



https://01pdf-summarizer.streamlit.app/