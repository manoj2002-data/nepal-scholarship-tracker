### Scholarship Tracker — `nepal-scholarship-tracker`

```markdown
# 🎓 Nepal Scholarship Tracker

**For Nepali Students Who Want to Study Abroad Without Agents**

**By Manoj Chaudhary | BCA, RK University | MCA (Online) Ongoing**
**Aspiring Data Engineer | Dhangadhi, Nepal to Europe**

## 🔴 Problem

Nepali students lose lakhs of rupees to agents because there is no transparent data on scholarships.

They don't know:
- Which scholarships accept MOI (Medium of Instruction) instead of IELTS?
- Which country gives most funding?
- Which scholarship is actually for Data Science / AI?

Agents hide this information to charge fees.

## ✅ Solution

A Data Analytics project using Python, Pandas, and Streamlit to clean and analyze scholarships for Nepali students.

**What it shows:**
- All scholarships in one table — Name, Country, Amount, Deadline, MOI / IELTS
- Scholarships by Country (Bar Chart)
- MOI vs IELTS (How many accept MOI?)
- Highest funding: Erasmus Mundus — Euro 33,600 for 2 years

## 🚀 Live Demo

**👉 [https://nepal-scholarship-tracker-rrfo9ar7ucjmap3u485pps.streamlit.app/]**

## 🛠️ Tech Used

- Python - Logic
- Pandas - Data Cleaning + Analysis
- Streamlit - Web App
- Matplotlib - Charts

## 📊 Key Findings

- **5 out of 10 scholarships** accept MOI instead of IELTS
- **Erasmus Mundus** gives highest funding: Euro 33,600 for 2 years
- **Germany and Finland** have most opportunities for Data Science
- **Turkiye Burslari** is best for Bachelor students — No IELTS needed

## 📂 Files

- `scholarships.csv` - Raw data (Scholarship, Country, Amount, Deadline, MOI/IELTS)
- `app.py` - Streamlit App
- `requirements.txt` - Dependencies
- `LICENSE` - MIT License

## ▶️ How to Run (Local)

```bash
pip install -r requirements.txt
streamlit run app.py
