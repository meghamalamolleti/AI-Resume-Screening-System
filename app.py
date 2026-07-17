import streamlit as st
import os

from utils.pdf_reader import extract_pdf_text
from utils.preprocess import preprocess_text
from utils.skill_extractor import extract_skills
from utils.matcher import match_skills

st.title("AI Resume Screening System")

uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

if uploaded_file is not None:

    file_path = os.path.join("resumes", uploaded_file.name)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("Resume uploaded successfully!")

    # Extract resume text
    text = extract_pdf_text(file_path)

    # Preprocess resume text
    clean_text = preprocess_text(text)

    # Extract resume skills
    skills = extract_skills(clean_text)

    # Display preprocessed text
    st.subheader("Preprocessed Resume Text")
    st.text_area("Preprocessed Resume Text", clean_text, height=500)

    # Display extracted skills
    st.subheader("Extracted Skills")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No skills found in the resume.")

    # ===========================
    # MODULE 6 STARTS HERE
    # ===========================

    st.subheader("Job Description")

    job_description = st.text_area(
        "Paste the Job Description Here",
        height=200
    )

    if job_description:

        # Preprocess Job Description
        clean_jd = preprocess_text(job_description)

        # Extract Job Description Skills
        jd_skills = extract_skills(clean_jd)

        # Match Resume and JD Skills
        score, matched, missing = match_skills(
            skills,
            jd_skills
        )

        # Display Match Percentage
        st.subheader("Resume Match Score")

        st.metric(
            "Match Percentage",
            f"{score:.2f}%"
        )

        # Display Matching Skills
        st.subheader("Matching Skills")

        if matched:
            for skill in sorted(matched):
                st.success(skill.title())
        else:
            st.warning("No matching skills found.")

        # Display Missing Skills
        st.subheader("Missing Skills")

        if missing:
            for skill in sorted(missing):
                st.error(skill.title())
        else:
            st.success("Excellent! No missing skills.")