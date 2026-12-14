
# 🚀 AI Resume Analyzer

An intelligent resume analysis web application built using Python and Streamlit. It analyzes PDF resumes and compares them with job descriptions to identify matching skills, missing skills, and resume-job similarity.

## 📌 Project Overview

The AI Resume Analyzer helps job seekers understand how well their resumes match specific job requirements.

Users can upload a PDF resume and enter a job description. The application extracts resume text, identifies technical skills, and calculates similarity using TF-IDF and Cosine Similarity.

## ✨ Features

- 📄 Upload resumes in PDF format.
- 🔍 Extract text from PDF resumes.
- 💡 Identify technical skills.
- 🎯 Compare resumes with job descriptions.
- 📊 Calculate resume-job similarity percentage.
- ✅ Display matching skills.
- ❌ Identify missing skills.
- 💡 Provide basic skill improvement suggestions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| PyPDF2 | PDF text extraction |
| Scikit-learn | Text processing and similarity |
| TF-IDF | Text vectorization |
| Cosine Similarity | Text similarity calculation |

## 📂 Project Structure

```text
ResumeAnalysis/
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/adityachavan18062006-arch/ResumeAnalysis.git
```

### 2. Navigate to the project folder

```bash
cd ResumeAnalysis
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🖥️ How to Use

1. Open the AI Resume Analyzer application.
2. Upload your resume in PDF format.
3. Enter or paste the job description.
4. Click the **Analyze Resume** button.
5. View the analysis results.
6. Review matching and missing skills.

## 📊 Analysis Results

The application helps users understand:

- Resume-job similarity percentage.
- Matching technical skills.
- Missing skills.
- Skills identified in the resume.
- Basic suggestions for improvement.

## ⚠️ Limitations

- Currently supports PDF resume uploads.
- Scanned PDFs may not provide readable text.
- Skill identification depends on the skills defined in the application.
- Similarity percentage is a text similarity measure, not an actual ATS score or guarantee of selection.

## 🔮 Future Improvements

- Support for DOCX resume uploads.
- Advanced NLP-based skill extraction.
- AI-powered resume improvement suggestions.
- Improved analysis dashboard.
- Advanced resume evaluation features.

## 🎯 Project Objective

The objective of this project is to apply Python programming, text processing, NLP concepts, and machine learning techniques to develop a practical resume analysis application.

## 👨‍💻 Author

**Aditya Krushnadev Chavan**

Artificial Intelligence and Data Science Student

GitHub: [My GitHub Profile](https://github.com/adityachavan18062006-arch)

## 🔗 Project Repository

[AI Resume Analyzer](https://github.com/adityachavan18062006-arch/ResumeAnalysis)

---

⭐ If you find this project useful, consider giving it a star!
