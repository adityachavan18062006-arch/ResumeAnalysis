
import streamlit as st
import PyPDF2
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Page configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Technical skills database
SKILLS = [
    "python", "java", "c++", "c", "sql",
    "machine learning", "deep learning",
    "artificial intelligence", "data science",
    "data analysis", "pandas", "numpy",
    "matplotlib", "scikit-learn", "tensorflow",
    "pytorch", "nlp", "natural language processing",
    "html", "css", "javascript", "react",
    "flask", "django", "streamlit",
    "mysql", "mongodb", "power bi",
    "tableau", "git", "github", "excel",
    "statistics", "data visualization",
    "cloud computing", "aws", "azure"
]


# Extract text from PDF
def extract_resume_text(pdf_file):
    try:
        reader = PyPDF2.PdfReader(pdf_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    except Exception as e:
        st.error(f"Error reading PDF: {e}")
        return ""


# Extract skills from text
def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return sorted(found_skills)


# Calculate similarity score
def calculate_similarity(resume, job_description):

    documents = [resume, job_description]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    vectors = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        vectors[0:1],
        vectors[1:2]
    )[0][0]

    return round(similarity * 100, 2)


# Main application
st.title("📄 AI Resume Analyzer")
st.write(
    "Analyze your resume and compare it with a job description."
)

st.divider()

# Two-column layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("Upload Your Resume")

    uploaded_file = st.file_uploader(
        "Upload PDF Resume",
        type=["pdf"]
    )

with col2:
    st.subheader("Job Description")

    job_description = st.text_area(
        "Paste the job description here",
        height=200,
        placeholder="Enter the skills and qualifications required..."
    )


# Analyze button
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        resume_text = extract_resume_text(uploaded_file)

        if not resume_text.strip():
            st.error(
                "No readable text found. "
                "This PDF may be scanned or image-based."
            )

        else:
            resume_skills = extract_skills(resume_text)
            job_skills = extract_skills(job_description)

            # Calculate similarity
            try:
                score = calculate_similarity(
                    resume_text,
                    job_description
                )

                matched_skills = [
                    skill for skill in job_skills
                    if skill in resume_skills
                ]

                missing_skills = [
                    skill for skill in job_skills
                    if skill not in resume_skills
                ]

                # Display results
                st.divider()
                st.header("📊 Resume Analysis Results")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Resume-Job Similarity",
                        f"{score}%"
                    )

                with col2:
                    st.metric(
                        "Matched Skills",
                        f"{len(matched_skills)} / {len(job_skills)}"
                    )

                st.progress(score / 100)

                st.caption(
                    "Similarity is a text-based comparison, "
                    "not a hiring probability or ATS score."
                )

                # Matched skills
                st.subheader("✅ Matching Skills")

                if matched_skills:
                    st.success(", ".join(matched_skills))
                else:
                    st.info("No matching skills found.")

                # Missing skills
                st.subheader("📌 Skills to Consider Learning")

                if missing_skills:
                    st.warning(", ".join(missing_skills))
                else:
                    st.success(
                        "All detected job-description skills are present."
                    )

                # All resume skills
                st.subheader("💡 Skills Found in Your Resume")

                if resume_skills:
                    st.write(", ".join(resume_skills))
                else:
                    st.info("No predefined technical skills detected.")

                # Suggestions
                st.subheader("🚀 Improvement Suggestions")

                if missing_skills:
                    for skill in missing_skills:
                        st.write(
                            f"- Consider learning {skill} "
                            "if it is relevant to your career goals."
                        )
                else:
                    st.write(
                        "Your resume contains all the detected "
                        "skills from this job description."
                    )

                st.info(
                    "Always include only skills and experience "
                    "that you genuinely possess."
                )

            except ValueError:
                st.error(
                    "Unable to compare the documents. "
                    "Please check the uploaded files and text."
                )

st.divider()

st.caption(
    "AI Resume Analyzer | Built using Python, NLP and Machine Learning"
)
