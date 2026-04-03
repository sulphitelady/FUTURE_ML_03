# main.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from matplotlib.backends.backend_pdf import PdfPages

from src.preprocessing import clean_text
from src.skill_extraction import extract_skills
from src.similarity import compute_similarity
from src.ranking import rank_candidates
from src.utils import skill_gap, explain_score

# -----------------------------
# LOAD DATASETS
# -----------------------------
resumes = pd.read_csv("data/resumes.csv")
jobs = pd.read_csv("data/job_descriptions.csv")

resumes = resumes.rename(columns={"Resume_str": "resume_text"})
resumes = resumes.dropna(subset=["resume_text"])
jobs = jobs.dropna(subset=["job_description"])

# -----------------------------
# CHOOSE JOB ROLE
# -----------------------------
job = jobs[jobs["job_title"].str.contains("Data Scientist", case=False, na=False)].iloc[0]
job_title = job["job_title"]
job_desc = job["job_description"]

print(f"\n🎯 Job Role: {job_title}\n")

# -----------------------------
# FILTER RELEVANT RESUMES
# -----------------------------
resumes = resumes[resumes["resume_text"].str.contains(
    "data|python|machine learning|ml|sql", case=False, na=False)]

if len(resumes) == 0:
    print("❌ No resumes matched the filter. Exiting.")
    exit()

# -----------------------------
# CLEAN TEXT & EXTRACT SKILLS
# -----------------------------
clean_job = clean_text(job_desc)
resumes["cleaned"] = resumes["resume_text"].apply(clean_text)

job_skills = extract_skills(clean_job)
resumes["skills"] = resumes["cleaned"].apply(extract_skills)

print(f"🧠 Required Skills: {job_skills}\n")

# -----------------------------
# COMPUTE SIMILARITY SCORES & RANK
# -----------------------------
scores = compute_similarity(
    resumes["cleaned"].tolist(),
    clean_job,
    resumes["skills"].tolist(),
    job_skills
)

ranked = rank_candidates(resumes, scores)
top_candidates = ranked.head(5).copy()

critical_skills = ['python', 'machine learning']

def compute_weighted_score(row):
    matched_critical = len([s for s in row['skills'] if s.lower() in [c.lower() for c in critical_skills]])
    return min(row['score'] + 0.05 * matched_critical, 1.0)

top_candidates['weighted_score'] = top_candidates.apply(compute_weighted_score, axis=1)
top_candidates['missing'] = top_candidates['skills'].apply(lambda s: skill_gap(s, job_skills))

# -----------------------------
# EXPORT RESULTS
# -----------------------------
top_candidates.to_csv("top_candidates.csv", index=False)
top_candidates.to_excel("top_candidates.xlsx", index=False)
print("✅ Top candidates exported to CSV and Excel.")

# -----------------------------
# TERMINAL OUTPUT
# -----------------------------
print("\n🏆 TOP CANDIDATES:\n")
for rank, (_, row) in enumerate(top_candidates.iterrows(), start=1):
    candidate_id = row.get("ID", "Unknown")
    missing = row["missing"]
    print(f"Rank: {rank}")
    print(f"Candidate ID: {candidate_id}")
    print(f"Score: {row['score']:.2f}")
    print(f"Weighted Score: {row['weighted_score']:.2f}")
    print(f"Match Level: {explain_score(row['score'])}")
    print(f"Skills Found: {row['skills']}")
    print(f"Missing Skills: {missing}")
    print("-" * 50)

# -----------------------------
# PDF REPORT
# -----------------------------
pdf_file = "candidate_report.pdf"
with PdfPages(pdf_file) as pdf:
    # Horizontal Bar
    fig, ax = plt.subplots(figsize=(10,6))
    ax.barh(top_candidates['ID'].astype(str), top_candidates['weighted_score'], color='skyblue')
    ax.set_xlabel("Weighted Score")
    ax.set_ylabel("Candidate ID")
    ax.set_title(f"Top Candidates for {job_title}")
    ax.invert_yaxis()
    pdf.savefig(fig)
    plt.close(fig)

    # Stacked Bar
    fig, ax = plt.subplots(figsize=(10,6))
    for i, row in enumerate(top_candidates.itertuples()):
        missing_critical = len([s for s in critical_skills if s.lower() not in [sk.lower() for sk in row.skills]])
        matched = len(row.skills)
        missing = len(skill_gap(row.skills, job_skills)) - missing_critical
        ax.barh(str(row.ID), matched, color='green', label='Matched' if i==0 else "")
        ax.barh(str(row.ID), missing, left=matched, color='red', label='Missing' if i==0 else "")
        ax.barh(str(row.ID), missing_critical, left=matched+missing, color='darkred', label='Missing Critical' if i==0 else "")
    ax.set_xlabel("Number of Skills")
    ax.set_ylabel("Candidate ID")
    ax.set_title("Skills Matched vs Missing (Critical Highlight)")
    ax.invert_yaxis()
    ax.legend()
    pdf.savefig(fig)
    plt.close(fig)

    # Heatmap
    heatmap_data = pd.DataFrame(0, index=top_candidates['ID'].astype(str), columns=job_skills)
    for idx, row in top_candidates.iterrows():
        for skill in row['skills']:
            if skill.lower() in [s.lower() for s in job_skills]:
                heatmap_data.at[str(row['ID']), skill] = 1
    fig, ax = plt.subplots(figsize=(12,5))
    sns.heatmap(heatmap_data, cmap="Greens", linewidths=.5, linecolor='gray', annot=True, cbar=True, ax=ax)
    ax.set_title(f"Skills Heatmap ({job_title})")
    pdf.savefig(fig)
    plt.close(fig)

    # WordCloud
    all_skills = [skill for skills in top_candidates['skills'] for skill in skills]
    wordcloud = WordCloud(width=800, height=400, background_color='white').generate(' '.join(all_skills))
    fig, ax = plt.subplots(figsize=(12,6))
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.set_title(f"Top Skills WordCloud ({job_title})")
    pdf.savefig(fig)
    plt.close(fig)

print(f"✅ PDF report generated: {pdf_file}")

# -----------------------------
# DASHBOARD DISPLAY (MATPLOTLIB)
# -----------------------------
fig, axs = plt.subplots(2,2, figsize=(18,12))

# Horizontal Bar
axs[0,0].barh(top_candidates['ID'].astype(str), top_candidates['weighted_score'], color='skyblue')
axs[0,0].set_xlabel("Weighted Score")
axs[0,0].set_ylabel("Candidate ID")
axs[0,0].set_title("Weighted Score per Candidate")
axs[0,0].invert_yaxis()

# Stacked Bar
for i, row in enumerate(top_candidates.itertuples()):
    missing_critical = len([s for s in critical_skills if s.lower() not in [sk.lower() for sk in row.skills]])
    matched = len(row.skills)
    missing = len(skill_gap(row.skills, job_skills)) - missing_critical
    axs[0,1].barh(str(row.ID), matched, color='green', label='Matched' if i==0 else "")
    axs[0,1].barh(str(row.ID), missing, left=matched, color='red', label='Missing' if i==0 else "")
    axs[0,1].barh(str(row.ID), missing_critical, left=matched+missing, color='darkred', label='Missing Critical' if i==0 else "")
axs[0,1].set_xlabel("Number of Skills")
axs[0,1].set_ylabel("Candidate ID")
axs[0,1].set_title("Skills Matched vs Missing")
axs[0,1].invert_yaxis()
axs[0,1].legend()

# Heatmap
sns.heatmap(heatmap_data, cmap="Greens", linewidths=.5, linecolor='gray', annot=True, cbar=True, ax=axs[1,0])
axs[1,0].set_title("Skills Heatmap")

# WordCloud
axs[1,1].imshow(wordcloud, interpolation='bilinear')
axs[1,1].axis('off')
axs[1,1].set_title("Top Skills WordCloud")

plt.tight_layout()
plt.show()