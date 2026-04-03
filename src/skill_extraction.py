import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS = [
    "python","java","c++","sql","machine learning","deep learning",
    "nlp","data analysis","data science","pandas","numpy","tensorflow",
    "keras","scikit-learn","excel","power bi","tableau",
    "communication","teamwork","problem solving","statistics",
    "big data","spark","hadoop","aws","azure"
]
def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return list(set(found))