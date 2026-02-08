import streamlit as st
import PyPDF2
import io
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(page_title="AI Resume Critique",
                   page_icon="📃", layout="centered")
st.title("AI RESUME CRITIQER")
st.markdown(
    "Upload your Resume and get AI-powered feedback tailored to your needs!")

OPENAI_API_KEY = os.getenv("OPEN_AI_KEY")

uploaded_file = st.file_uploader(
    "Upload your resume (PDF or TXT)", type=["pdf", "txt"])
job_role = st.text_input("Enter the job role your targeting (Optional)")

analyze = st.button("Analyze Resume")


def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text()+"\n"
    return text


def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        # return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
        return extract_text_from_pdf(uploaded_file)
    else:

        return uploaded_file.read().decode("utf-8", errors="ignore")


if analyze and uploaded_file:
    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("file does not have any content...")
            st.stop()

        prompt = f"""please analyze this resume and provide constructive feedback.
        focus on the following aspects:
        1.Content clarity and impact
        2.Sills presentation
        3.Experiance description
        4.Specific improvements for {job_role if job_role else 'general job application'}
        Resume content:
        {file_content}

        please provide your analysis in clear,stractured format with specific recommendations."""

        client = OpenAI(api_key=OPENAI_API_KEY,
                        base_url="https://openrouter.ai/api/v1")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "you are an expert resume reviewer with years of experiance in HR and recruitment."}, {
                    "role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        st.markdown("Analysis Results")
        st.markdown(response.choices[0].message.content)
    except Exception as e:
        st.error(f"An error occured:{str(e)}")
