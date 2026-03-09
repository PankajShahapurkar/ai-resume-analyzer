import streamlit as st
import matplotlib.pyplot as plt
from resume_parser import extract_text_from_pdf
from skill_extractor import extract_skills
from similarity import calculate_similarity

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="wide")

st.title("📄 AI Resume Analyzer")
st.write("Analyze how well your resume matches a job description.")

# Load skills database
with open("skills_db.txt", "r") as f:
    skills_db = [skill.strip().lower() for skill in f.readlines() if skill.strip()]

# Input section
col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

with col2:
    job_text = st.text_area("Paste Job Description")

if uploaded_file and job_text:

    # Save uploaded resume
    with open("temp_resume.pdf", "wb") as f:
        f.write(uploaded_file.getbuffer())

    # Extract text from resume
    resume_text = extract_text_from_pdf("temp_resume.pdf")

    # Extract skills
    resume_skills = extract_skills(resume_text, skills_db)
    job_skills = extract_skills(job_text, skills_db)

    # Semantic similarity score
    semantic_score = calculate_similarity(
        " ".join(resume_skills),
        job_text
    )

    # Skill matching
    matched_skills = set(resume_skills) & set(job_skills)

    if len(job_skills) > 0:
        skill_score = (len(matched_skills) / len(job_skills)) * 100
    else:
        skill_score = 0

    missing_skills = list(set(job_skills) - set(resume_skills))

    st.divider()
    st.header("📊 Match Results")

    # Score section
    score1, score2 = st.columns(2)

    with score1:
        st.metric("Semantic Match Score", f"{semantic_score:.2f}%")
        st.progress(int(semantic_score))

    with score2:
        st.metric("ATS Skill Match Score", f"{skill_score:.2f}%")
        st.progress(int(skill_score))

    # Resume quality indicator
    if skill_score >= 80:
        st.success("Strong Resume for this job 🎯")
    elif skill_score >= 50:
        st.warning("Moderate Match – Consider improving skills ⚠️")
    else:
        st.error("Low Match – Resume needs improvement ❌")

    st.divider()

    # Three column section
    col1, col2, col3 = st.columns(3)

    # Resume Skills
    with col1:
        st.subheader("🧠 Resume Skills")
        for skill in resume_skills:
            if skill.strip():
                st.markdown(f"- `{skill}`")

    # Job Skills
    with col2:
        st.subheader("📋 Job Skills")
        for skill in job_skills:
            st.markdown(f"- `{skill}`")

    # Chart Column
    with col3:
        st.subheader("📈 Skill Match Chart")

        matched_count = len(matched_skills)
        missing_count = len(missing_skills)

        labels = ["Matched Skills", "Missing Skills"]
        values = [matched_count, missing_count]

        fig, ax = plt.subplots(figsize=(4,4))
        ax.pie(values, labels=labels, autopct='%1.1f%%')

        st.pyplot(fig)

    st.divider()

    # Missing skills section
    st.subheader("❗ Missing Skills")

    if missing_skills:
        for skill in missing_skills:
            st.markdown(f"- 🔴 **{skill}**")
    else:
        st.success("No missing skills!")

    # Skill recommendations
    suggestions = {
        "docker": "Learn Docker for deploying ML models.",
        "nlp": "Study Natural Language Processing.",
        "tensorflow": "Learn TensorFlow for deep learning.",
        "pytorch": "Improve deep learning using PyTorch."
    }

    st.subheader("📚 Skill Recommendations")

    for skill in missing_skills:
        if skill in suggestions:
            st.info(f"**{skill}** → {suggestions[skill]}")

    st.divider()

    # Download report
    report = f"""
Resume Skills: {resume_skills}

Job Skills: {job_skills}

Matched Skills: {list(matched_skills)}

Missing Skills: {missing_skills}

Semantic Score: {semantic_score:.2f}%
Skill Match Score: {skill_score:.2f}%
"""

    st.download_button(
        label="📥 Download Analysis Report",
        data=report,
        file_name="resume_analysis.txt"
    )