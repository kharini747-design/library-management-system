import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from skills import extract_skills

ACTION_VERBS = ["built", "developed", "designed", "implemented", "created",
                "led", "optimized", "analyzed", "deployed", "integrated"]
SECTIONS = ["education", "skills", "projects", "certifications", "internship"]


def clean(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def text_similarity(resume, jd):
    vec = TfidfVectorizer(stop_words="english")
    tfidf = vec.fit_transform([clean(resume), clean(jd)])
    return float(cosine_similarity(tfidf[0], tfidf[1])[0][0])


def analyze(resume, jd):
    r_skills, j_skills = extract_skills(resume), extract_skills(jd)
    matched = sorted(r_skills & j_skills)
    missing = sorted(j_skills - r_skills)

    sim = text_similarity(resume, jd)
    skill_score = len(matched) / len(j_skills) if j_skills else 0.0
    final = 0.4 * sim + 0.6 * skill_score

    low = resume.lower()
    tips = []
    if missing:
        tips.append("Add these skills if you genuinely have them: " + ", ".join(missing))
    for sec in SECTIONS:
        if sec not in low:
            tips.append(f"Consider adding a '{sec.title()}' section.")
    if not any(v in low for v in ACTION_VERBS):
        tips.append("Start bullet points with action verbs (built, developed, implemented).")
    if len(resume.split()) > 700:
        tips.append("Resume looks long. Freshers should keep it to one page.")
    if not tips:
        tips.append("Looks strong for this job description.")

    return {"score": round(final * 100, 1), "text_sim": round(sim * 100, 1),
            "skill_score": round(skill_score * 100, 1),
            "matched": matched, "missing": missing, "tips": tips}
