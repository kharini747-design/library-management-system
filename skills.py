import re
import pandas as pd

SKILLS = pd.read_csv("data/skills.csv")["skill"].str.lower().tolist()


def extract_skills(text):
    """Return the set of known skills that appear in the text."""
    text = text.lower()
    found = set()
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9+#])" + re.escape(skill) + r"(?![a-z0-9+#])"
        if re.search(pattern, text):
            found.add(skill)
    return found
