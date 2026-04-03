# Candidate Screening & Dashboard Project

This project automates the screening of resumes for a given job role using Python. It extracts skills, ranks candidates, and generates a comprehensive dashboard and PDF report for visualization and decision-making.

---

## 🎯 Dashboard Includes

- **Weighted score per candidate**  
- **Skills matched vs missing (stacked)**  
- **Skills heatmap**  
- **WordCloud of top skills**

---

## ⚙️ Features

- Preprocess resumes and job descriptions using NLP techniques  
- Extract relevant skills from resumes and job descriptions  
- Compute similarity scores between candidate skills and job requirements  
- Rank candidates and highlight critical skills  
- Export results to **CSV**, **Excel**, and **PDF reports**  
- Visualize results in interactive dashboard and matplotlib figures

---

## 🛠️ Installation

1. **Clone the repository**:

```bash
git clone https://github.com/sulphitelady/FUTURE_ML_03.git
cd FUTURE_ML_03
Create a virtual environment (recommended):
# Windows
python -m venv venv
venv\Scripts\activate

# Linux / Mac
python -m venv venv
source venv/bin/activate

Install dependencies:
pip install -r requirements.txt

🚀 Usage
Place your resumes CSV and job descriptions CSV inside the data/ folder.
Resumes column: Resume_str
Job descriptions column: job_description
Run the main script:
python main.py
Outputs generated:
Top candidates CSV: top_candidates.csv
Top candidates Excel: top_candidates.xlsx
PDF report: candidate_report.pdf
Interactive dashboard: displayed via matplotlib

📁 Folder Structure
project/
│
├─ data/
│  ├─ resumes.csv
│  └─ job_descriptions.csv
│
├─ src/
│  ├─ preprocessing.py
│  ├─ skill_extraction.py
│  ├─ similarity.py
│  ├─ ranking.py
│  └─ utils.py
│
├─ main.py
├─ interactive_dashboard_terminal.py
├─ requirements.txt
└─ README.md

🧩 Dependencies
Python 3.10+
pandas
matplotlib
seaborn
wordcloud
nltk
dash
plotly
🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request.

📬 Contact

Author: Namra Mughal