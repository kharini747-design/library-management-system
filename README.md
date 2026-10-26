# AI Resume Analyzer and Job Matcher

Upload a resume (PDF/DOCX) and a job description to get a match score, matched and missing skills, and improvement tips.

## How it works
1. Extract text from the resume (pdfplumber / python-docx)
2. Extract skills from resume and job description using a 70+ skill list
3. TF-IDF + cosine similarity gives a text match score
4. Final score = 0.4 x text similarity + 0.6 x skills match
5. Rule-based suggestions (missing skills, sections, action verbs, length)

## Run locally
pip install -r requirements.txt
streamlit run app.py

## Tech
Python, Streamlit, scikit-learn, pdfplumber, python-docx, Pandas
