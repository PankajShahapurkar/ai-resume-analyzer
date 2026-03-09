import re

def clean_text(text):
    text = text.lower()

    # keep + # . for skills like c++, c#, node.js
    text = re.sub(r"[^\w\s#+.]", " ", text)

    return text


def extract_skills(text, skills_db):

    text = clean_text(text)

    found_skills = []

    words = set(text.split())

    for skill in skills_db:

        skill = skill.lower()

        # special skills like c++, c#, node.js
        if "+" in skill or "#" in skill or "." in skill:
            if skill in text:
                found_skills.append(skill)

        else:
            if skill in words:
                found_skills.append(skill)

    return list(set(found_skills))