
import streamlit as st
import re
import math
from collections import Counter
from pypdf import PdfReader

# Page settings
st.set_page_config(
    page_title="SmartHire AI",
    page_icon="🤖",
    layout="centered"
)

# Dark Theme Styling
st.markdown("""
<style>
.stApp {
    background-color: #0B0B14;
    color: #FFFFFF;
}

h1, h2, h3 {
    color: #FFFFFF !important;
}

p, label, span {
    color: #D1D5DB;
}

.stTextArea textarea {
    background-color: #171727;
    color: white;
    border: 1px solid #6C4AB6;
    border-radius: 10px;
}

.stButton button {
    background: linear-gradient(90deg, #7C3AED, #2563EB);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 25px;
    font-weight: bold;
}

.stButton button:hover {
    border: 1px solid #A78BFA;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# Title
st.title("🤖 SmartHire AI")

st.markdown("""
<div style="
    background: linear-gradient(135deg, #241044, #111827);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #6C4AB6;
    text-align: center;
">
    <h1 style="color: white; font-size: 38px;">
        🤖 SmartHire AI
    </h1>
    <p style="color: #C4B5FD; font-size: 17px;">
        AI Resume Analyzer & Job Match Assistant
    </p>
    <p style="color: #D1D5DB;">
        Analyze your resume. Discover your potential.
    </p>
</div>
""", unsafe_allow_html=True)

st.subheader("AI Resume Analyzer & Job Match Assistant")

st.write(
    "Upload your resume and compare it with a job description."
)

st.markdown("""
<style>
.stat-card {
    background: linear-gradient(135deg, #1E1B35, #171727);
    border: 1px solid #493477;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    min-height: 125px;
}
.stat-card h2 {
    color: #A78BFA;
    font-size: 27px;
}
.stat-card p {
    color: #D1D5DB;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="stat-card">
        <h2>📄</h2>
        <p>Resume Analyzer</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-card">
        <h2>🎯</h2>
        <p>Job Matching</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-card">
        <h2>🔍</h2>
        <p>Skills Detection</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# Resume upload

# Sidebar Navigation

st.sidebar.markdown("""
<h2 style="color:#A78BFA;">🤖 SmartHire AI</h2>
<p style="color:#D1D5DB;">Your Career Assistant</p>
<hr>
""", unsafe_allow_html=True)

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📄 Resume Analyzer",
        "🎯 Job Matching",
        "🔍 Skills Analysis",
        "ℹ️ About Project"
    ]
)
if menu == "🏠 Home":
    st.title("🏠 Welcome to SmartHire AI")

    st.subheader("Your AI Career Assistant")

    st.write("""
    Welcome! SmartHire AI helps you improve your resume
    and find how well your skills match a job.
    """)

    st.info("Upload your resume and start your career journey!")

    st.markdown("### 🚀 What You Can Do")
    st.write("📄 Analyze your Resume")
    st.write("🎯 Check Job Matching Score")
    st.write("🔍 Detect Missing Skills")
    st.write("💡 Get Improvement Suggestions")

if menu == "ℹ️ About Project":
    st.title("ℹ️ About SmartHire AI")
    st.write("Welcome to SmartHire AI!")

    st.markdown("""
    ### 🚀 Project Overview

    SmartHire AI is an AI-powered Resume Analyzer
    and Job Match Assistant.

    ### ✨ Key Features
    - 📄 Resume PDF Analysis
    - 🎯 Job Matching Score
    - 🔍 Missing Skills Detection
    - 💡 Resume Improvement Suggestions

    ### 👨‍💻 Developer Details
    - **Name:** Aditya Arya
    - **Course:** BCA
    - **Project:** SmartHire AI
    """)
st.header("📄 Upload Your Resume")

resume = st.file_uploader(
    "Choose your PDF resume",
    type=["pdf"]
)

resume_text = ""

if resume is not None:
    try:
        reader = PdfReader(resume)

        for page in reader.pages:
            resume_text += page.extract_text() or ""

        if resume_text.strip():
            st.success("Resume uploaded successfully!")

            st.subheader("Extracted Resume Text")

            st.text_area(
                "Your Resume Content",
                resume_text,
                height=250
            )
        else:
            st.warning(
                "No readable text found in this PDF."
            )

    except Exception as e:
        st.error(f"Error reading PDF: {e}")


# Job Description
st.header("🎯 Job Description")

job_description = st.text_area(
    "Paste the job description here:",
    height=200,
    placeholder="Paste job requirements here..."
)


# Matching function
def calculate_similarity(text1, text2):

    words1 = re.findall(
        r'\b[a-zA-Z]+\b',
        text1.lower()
    )

    words2 = re.findall(
        r'\b[a-zA-Z]+\b',
        text2.lower()
    )

    all_words = set(words1 + words2)

    count1 = Counter(words1)
    count2 = Counter(words2)

    vector1 = [count1[word] for word in all_words]
    vector2 = [count2[word] for word in all_words]

    dot_product = sum(
        a * b for a, b in zip(vector1, vector2)
    )

    magnitude1 = math.sqrt(
        sum(a * a for a in vector1)
    )

    magnitude2 = math.sqrt(
        sum(b * b for b in vector2)
    )

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (
        magnitude1 * magnitude2
    )


# Analyze button
if st.button("🚀 Analyze Resume"):

    if resume is None:
        st.warning("Please upload your resume first.")

    elif not resume_text.strip():
        st.warning("Resume text could not be extracted.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        score = calculate_similarity(
            resume_text,
            job_description
        )

        match_percentage = round(
            score * 100, 2
        )

        st.header("📊 Resume Analysis Result")

        st.metric(
            "Resume Match Score",
            f"{match_percentage}%"
        )

        st.progress(float(score))

        st.success("Resume analysis completed!")

        st.info(
            "This score measures text similarity, "
            "not actual hiring probability."
        )
                # Skills Detection
        st.subheader("🔍 Skills Analysis")

        skills = {
            "Python": ["python"],
            "SQL": ["sql", "mysql"],
            "Machine Learning": ["machine learning", "ml"],
            "Data Analysis": ["data analysis", "pandas"],
            "Problem Solving": ["problem solving"],
            "Communication": ["communication"]
        }

        resume_lower = resume_text.lower()
        job_lower = job_description.lower()

        matched_skills = []
        missing_skills = []

        for skill, keywords in skills.items():
            required = any(word in job_lower for word in keywords)
            found = any(word in resume_lower for word in keywords)

            if required and found:
                matched_skills.append(skill)
            elif required and not found:
                missing_skills.append(skill)

        st.write("✅ Skills Found in Resume")

        for skill in matched_skills:
            st.success(skill)

        st.write("❌ Missing Skills")

        for skill in missing_skills:
            st.warning(skill)

        if not missing_skills:
            st.success("No missing skills!")

        # Resume Improvement Suggestions
        st.subheader("💡 Resume Improvement Suggestions")

        if missing_skills:
            st.write("Consider learning or highlighting these skills:")

            for skill in missing_skills:
                st.info(f"Add or improve your {skill} knowledge.")

        if "project" not in resume_text.lower():
            st.info("Add a Projects section to your resume.")

        if "education" not in resume_text.lower():
            st.info("Add an Education section to your resume.")

        if "experience" not in resume_text.lower():
            st.info("Add your internship or work experience, if available.")

        st.success("Resume suggestions generated!")

# Footer
st.divider()

st.caption(
    "Developed by BCA Student Aditya Arya "
)
