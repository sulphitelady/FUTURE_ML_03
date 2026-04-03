def skill_gap(candidate_skills, job_skills):
    return list(set(job_skills) - set(candidate_skills))


def explain_score(score):
    if score > 0.75:
        return "Excellent Match"
    elif score > 0.5:
        return "Good Match"
    elif score > 0.3:
        return "Average Match"
    else:
        return "Low Match"