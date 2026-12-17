from app import extract_pdf_text
from app import analyze_resume
from app import generate_structure_output
import streamlit as st


def main():
    st.set_page_config(page_title="Resume Analyzer")
    st.title("Resume Analyzer")

    uploaded_file = st.file_uploader("Upload your resume", type=["pdf"])
    job_description = st.text_area("Paste the job description")

    if st.button("Analyze resume"):
        if uploaded_file is None:
            st.error("Please upload a PDF resume.")
            return
        if not job_description.strip():
            st.error("Please enter a job description.")
            return

        with st.spinner("Analyzing your resume..."):
            resume_text = extract_pdf_text(uploaded_file)
            report_json = analyze_resume(job_description.strip(), resume_text)
            report = generate_structure_output(report_json)

        st.subheader("Analysis")
        st.code(report, language="json")

if __name__ == "__main__":
    main()