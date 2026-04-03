# src/similarity.py

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def compute_similarity(resumes, job_desc, resume_skills, job_skills):
    """
    Compute similarity between each resume and the job description.
    Combines TF-IDF text similarity and skill matching.
    
    Parameters:
    - resumes: list of cleaned resume texts
    - job_desc: cleaned job description string
    - resume_skills: list of lists of skills extracted from each resume
    - job_skills: list of skills extracted from job description
    
    Returns:
    - final_scores: numpy array of scores between 0 and 1
    """

    # --------- TF-IDF TEXT SIMILARITY ---------
    vectorizer = TfidfVectorizer()
    documents = resumes + [job_desc]
    vectors = vectorizer.fit_transform(documents)
    text_scores = cosine_similarity(vectors[-1], vectors[:-1])[0]

    # --------- SKILL MATCH SCORE ---------
    skill_scores = []
    job_skills_set = set([s.lower() for s in job_skills])
    for skills in resume_skills:
        resume_set = set([s.lower() for s in skills])
        matched = len(resume_set & job_skills_set)
        total = len(job_skills_set) if len(job_skills_set) > 0 else 1
        skill_scores.append(matched / total)
    skill_scores = np.array(skill_scores)

    # --------- COMBINE SCORES ---------
    # Weight: 60% text similarity, 40% skill match
    final_scores = (0.6 * text_scores) + (0.4 * skill_scores)

    # Optional: Normalize to 0-1 scale (not strictly necessary)
    final_scores = final_scores / final_scores.max()

    return final_scores