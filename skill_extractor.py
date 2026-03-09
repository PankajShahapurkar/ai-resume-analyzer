import spacy

# Load NLP model
nlp = spacy.load("en_core_web_sm")

def extract_skills(text, skills_db):

    doc = nlp(text.lower())

    extracted_skills = []

    for skill in skills_db:
        if skill in text.lower():
            extracted_skills.append(skill)

    return list(set(extracted_skills))