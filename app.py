
import streamlit as st
import re
import math
from collections import Counter
from pypdf import PdfReader

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SmartHire AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------- DARK THEME ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080B18, #111827);
    color: #F9FAFB;
}
h1, h2, h3 {
    color: #C4B5FD !important;
}
p, label, li {
    color: #E5E7EB;
}
.stat-card {
    background: linear-gradient(135deg, #1E1B4B, #312E81);
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #6366F1;
    text-align: center;
    margin-bottom: 15px;
}
.stat-card h3 {
    color: #C4B5FD !important;
}
.stat-card p {
    color: white !important;
    font-size: 15px;
}
.profile-card {
    background: #171C32;
    border: 1px solid #6366F1;
    padding: 22px;
    border-radius: 15px;
}
a {
    color: #A78BFA !important;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown("""
<div style="text-align:center; padding:15px;">
    <h1 style="
        font-size:45px;
        background:linear-gradient(90deg,#A78BFA,#60A5FA);
        -webkit-background-clip:text;
        -webkit-text-fill-color:transparent;">
        🤖 SmartHire AI
    </h1>
    <h3>Your AI Resume Analyzer & Job Match Assistant</h3>
    <p>Analyze your resume. Discover skill gaps. Improve your career opportunities.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- DASHBOARD CARDS ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="stat-card">
        <h3>📄 Resume Analyzer</h3>
        <p>Extract and analyze resume content</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-card">
        <h3>🎯 Job Matching</h3>
        <p>Compare resume with job descriptions</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-card">
        <h3>🔍 Skills Detection</h3>
        <p>Identify missing skills and improvements</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("""
# 🤖 SmartHire AI
### Your Career Assistant
---
""")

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

# ---------------- SKILLS LIST ----------------
skills_list = [
    "python", "java", "c", "c++", "html", "css",
    "javascript", "sql", "mysql", "mongodb",
    "react", "node.js", "django", "flask",
    "streamlit", "machine learning", "artificial intelligence",
    "data analysis", "excel", "pandas", "numpy",
    "communication", "problem solving", "teamwork",
    "leadership", "git", "github", "operating system",
    "data structures", "algorithms", "dbms",
    "software engineering", "web development"
]

# ---------------- TEXT MATCHING FUNCTION ----------------
def calculate_similarity(resume_text, job_text):
    resume_words = re.findall(r'\b[a-zA-Z0-9+#.]+\b', resume_text.lower())
    job_words = re.findall(r'\b[a-zA-Z0-9+#.]+\b', job_text.lower())

    resume_count = Counter(resume_words)
    job_count = Counter(job_words)

    all_words = set(resume_count) | set(job_count)

    dot_product = sum(
        resume_count[word] * job_count[word]
        for word in all_words
    )

    resume_magnitude = math.sqrt(
        sum(value ** 2 for value in resume_count.values())
    )
    job_magnitude = math.sqrt(
        sum(value ** 2 for value in job_count.values())
    )

    if resume_magnitude == 0 or job_magnitude == 0:
        return 0

    score = dot_product / (resume_magnitude * job_magnitude)
    return round(score * 100, 2)


# ---------------- HOME PAGE ----------------
if menu == "🏠 Home":

    st.title("🏠 Welcome to SmartHire AI")
    st.subheader("Your AI Career Assistant")

    st.write("""
    SmartHire AI is a resume analysis and job matching application.
    It helps users understand how closely their resume matches a
    particular job description.
    """)

    st.info("Upload your resume and start your career journey!")

    st.markdown("### 🚀 What You Can Do")

    st.write("📄 Analyze your Resume")
    st.write("🎯 Check Job Matching Score")
    st.write("🔍 Detect Missing Skills")
    st.write("💡 Get Resume Improvement Suggestions")

    st.markdown("### ✨ Built to Support Your Career")
    st.write("""
    SmartHire AI helps job seekers identify skill gaps,
    understand job requirements and improve their resumes.
    """)


# ---------------- RESUME ANALYZER ----------------
elif menu == "📄 Resume Analyzer":

    st.title("📄 Resume Analyzer")

    uploaded_file = st.file_uploader(
        "Upload Your Resume (PDF)",
        type=["pdf"]
    )

    job_description = st.text_area(
        "Paste Job Description Here",
        height=200,
        placeholder="Paste the job requirements here..."
    )

    if st.button("🚀 Analyze Resume", use_container_width=True):

        if uploaded_file is None:
            st.warning("Please upload your resume PDF first.")

        elif not job_description.strip():
            st.warning("Please enter a job description.")

        else:
            try:
                pdf_reader = PdfReader(uploaded_file)

                resume_text = ""
                for page in pdf_reader.pages:
                    resume_text += page.extract_text() or ""

                if not resume_text.strip():
                    st.error("No readable text found. Please upload a text-based PDF.")

                else:
                    st.success("Resume uploaded and analyzed successfully!")

                    with st.expander("📃 View Extracted Resume Text"):
                        st.write(resume_text)

                    # MATCH SCORE
                    score = calculate_similarity(
                        resume_text,
                        job_description
                    )

                    st.markdown("## 🎯 Resume Matching Score")
                    st.progress(score / 100)
                    st.metric("Matching Score", f"{score}%")

                    st.caption(
                        "This score measures text similarity between the resume "
                        "and job description. It is not a hiring probability."
                    )

                    # MISSING SKILLS
                    st.markdown("## 🔍 Skills Analysis")

                    resume_lower = resume_text.lower()
                    job_lower = job_description.lower()

                    required_skills = [
                        skill for skill in skills_list
                        if skill in job_lower
                    ]

                    found_skills = [
                        skill for skill in required_skills
                        if skill in resume_lower
                    ]

                    missing_skills = [
                        skill for skill in required_skills
                        if skill not in resume_lower
                    ]

                    st.write("### ✅ Skills Found")
                    if found_skills:
                        for skill in found_skills:
                            st.write(f"✔️ {skill.title()}")
                    else:
                        st.info("No matching skills detected from the skills list.")

                    st.write("### ❌ Missing Skills")
                    if missing_skills:
                        for skill in missing_skills:
                            st.write(f"• {skill.title()}")
                    else:
                        st.success("No missing skills detected from our skills list!")

                    # IMPROVEMENT SUGGESTIONS
                    st.markdown("## 💡 Resume Improvement Suggestions")

                    if missing_skills:
                        st.write(
                            "Consider learning or gaining practical experience "
                            "in these skills, if they are relevant to your career:"
                        )
                        for skill in missing_skills:
                            st.write(f"👉 Add relevant experience with {skill.title()}")

                    if score < 30:
                        st.write("👉 Tailor your resume more closely to the job description.")
                    elif score < 60:
                        st.write("👉 Add relevant projects and experience where applicable.")
                    else:
                        st.write("👉 Your resume has good text similarity with this job description.")

                    st.write("👉 Highlight relevant projects and achievements.")
                    st.write("👉 Keep your resume clear, readable and well structured.")

            except Exception as e:
                st.error(f"Something went wrong: {e}")


# ---------------- JOB MATCHING PAGE ----------------
elif menu == "🎯 Job Matching":

    st.title("🎯 Job Matching")

    st.write("""
    Compare your resume with a job description to understand
    how closely their content matches.
    """)

    st.info("""
    Go to the Resume Analyzer section, upload your PDF resume
    and paste a job description to calculate the matching score.
    """)

    st.markdown("### How It Works")

    st.write("1. Upload your resume in PDF format.")
    st.write("2. Paste the job description.")
    st.write("3. Click on Analyze Resume.")
    st.write("4. View your matching score and skill gaps.")


# ---------------- SKILLS ANALYSIS PAGE ----------------
elif menu == "🔍 Skills Analysis":

    st.title("🔍 Skills Analysis")

    st.write("""
    SmartHire AI checks for selected technical and professional
    skills in your resume and job description.
    """)

    st.markdown("### 💻 Technical Skills")
    st.write("""
    Python, Java, C, C++, HTML, CSS, JavaScript, SQL,
    MySQL, MongoDB, React, Node.js, Django, Flask,
    Streamlit, Machine Learning, Artificial Intelligence,
    Data Analysis, Excel, Pandas, NumPy, Git and GitHub.
    """)

    st.markdown("### 🤝 Soft Skills")
    st.write("""
    Communication, Problem Solving, Teamwork and Leadership.
    """)

    st.info(
        "The skills detector uses a predefined list. "
        "It may not detect every possible skill or variation."
    )


# ---------------- ABOUT PROJECT PAGE ----------------
elif menu == "ℹ️ About Project":

    st.title("ℹ️ About SmartHire AI")

    st.markdown("""
    <div class="profile-card">
        <h2>🤖 SmartHire AI</h2>
        <p>
        An AI-inspired Resume Analyzer and Job Match Assistant
        developed as a BCA portfolio project.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### ✨ Project Features")

    st.write("📄 PDF Resume Text Extraction")
    st.write("🎯 Resume and Job Description Matching")
    st.write("🔍 Missing Skills Detection")
    st.write("💡 Resume Improvement Suggestions")
    st.write("🌙 Dark Theme Dashboard")

    st.markdown("---")
    st.markdown("## 👨‍💻 Developer Profile")

    st.markdown("""
    <div class="profile-card">
        <h2>Aditya Arya</h2>
        <h4>Bachelor of Computer Applications (BCA)</h4>
        <p><b>College:</b> VIPS</p>
        <p><b>Semester:</b> 3rd Semester</p>
        <p><b>Project:</b> SmartHire AI</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🔗 Connect With Me")

    st.markdown(
        "💼 **LinkedIn:** [Aditya Arya](https://www.linkedin.com/in/aditya-arya-29a8ba393/)"
    )

    st.markdown(
        "🐙 **GitHub:** [aryaaditya0280-lgtm](https://github.com/aryaaditya0280-lgtm)"
    )

    st.markdown("---")
    st.markdown("### 📚 Academic Coursework – First 3 Semesters")

    st.write("""
    **Programming:**
    - Python Programming
    - Programming for Problem Solving using C
    - Data Structures and Algorithms using C

    **Computer Science:**
    - Software Engineering
    - Operating System
    - Computer Organization and Architecture
    - Database Management System
    - Fundamentals of Information Technology

    **Web Development:**
    - Web Technologies
    - Web Based Programming

    **Data & Mathematics:**
    - Introduction to Data Analytics
    - Statistical Analysis using Excel
    - Discrete Mathematics
    - Applied Mathematics

    **Other Subjects:**
    - Principles of Management and Organizational Behaviour
    - Technical Communication
    - Human Values
    - Environmental Studies
    """)

    st.markdown("---")
    st.caption("Developed by Aditya Arya | BCA | VIPS")


# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown("""
<div style="text-align:center; color:#A78BFA; padding:10px;">
    <p>🤖 SmartHire AI | Developed by Aditya Arya</p>
    <p>© 2026 SmartHire AI. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
