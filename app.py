import streamlit as st
from parser import extract_text
from matcher import analyze

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")
st.title("📄 AI Resume Analyzer and Job Matcher")
st.caption("Upload your resume, paste a job description, and see how well they match.")

resume_file = st.file_uploader("Upload resume (PDF or DOCX)", type=["pdf", "docx"])
jd = st.text_area("Paste the job description", height=220)

if st.button("Analyze"):
    if not resume_file or not jd.strip():
        st.warning("Please upload a resume and paste a job description.")
    else:
        resume = extract_text(resume_file)
        res = analyze(resume, jd)

        st.metric("Overall match", f"{res['score']}%")
        st.progress(min(int(res["score"]), 100))
        c1, c2 = st.columns(2)
        c1.metric("Text similarity", f"{res['text_sim']}%")
        c2.metric("Skills match", f"{res['skill_score']}%")

        st.subheader("✅ Matched skills")
        st.success(", ".join(res["matched"]) or "None found")
        st.subheader("❌ Missing skills")
        st.error(", ".join(res["missing"]) or "None, great!")

        st.subheader("💡 Suggestions")
        for t in res["tips"]:
            st.write("- " + t)
