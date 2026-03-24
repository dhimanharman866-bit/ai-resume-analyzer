import streamlit as st
from pdf_utils import extract_from_pdf
from parser import parse_resume
from ml_model import predict
from scoring import score_resume
from utils import skill_gap

# Page config
st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

# Minimal clean styling
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.stButton>button {
    border-radius: 8px;
    height: 3em;
    width: 100%;
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("AI Resume Analyzer")
st.markdown("Analyze resumes using machine learning and language models")

st.divider()

# Upload section
col1, col2 = st.columns([2, 1])

with col1:
    uploaded_file = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

with col2:
    st.markdown("**Guidelines**")
    st.markdown("""
    - Keep formatting clean  
    - Include relevant skills  
    - Mention projects and experience  
    """)

# Processing
if uploaded_file is not None:

    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    text = extract_from_pdf("temp.pdf")

    st.subheader("Resume Preview")
    st.code(text[:400] + "...")

    if st.button("Analyze Resume"):

        with st.spinner("Processing..."):
            data = parse_resume(text)
            role = predict(text)
            score = score_resume(text)
            missing = skill_gap(role, data.skills)

        st.divider()

        # Layout
        col1, col2 = st.columns(2)

        # Profile section
        with col1:
            st.subheader("Profile")
            st.write(f"Name: {data.name}")
            st.write(f"Skills: {', '.join(data.skills)}")

        # Role section
        with col2:
            st.subheader("Predicted Role")
            st.info(role)

        st.divider()

        # Score section
        st.subheader("Resume Evaluation")

        st.write(f"Score: {score.score}/100")

        col3, col4 = st.columns(2)

        with col3:
            st.markdown("**Strengths**")
            for s in score.strengths:
                st.write(f"- {s}")

        with col4:
            st.markdown("**Improvements**")
            for i in score.improvements:
                st.write(f"- {i}")

        st.divider()

        # Skill gap
        st.subheader("Skill Gap Analysis")

        if missing:
            st.write(", ".join(missing))
        else:
            st.write("No major skill gaps detected")

import os

if os.path.exists("temp.pdf"):
    os.remove("temp.pdf")