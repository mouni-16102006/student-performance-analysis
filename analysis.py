"""Student Performance Data Analysis
Tools: Python, NumPy, Pandas, Matplotlib
Run:   python analysis.py
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "students.csv"
CHART_DIR = Path("charts")
CHART_DIR.mkdir(exist_ok=True)
SUBJECTS = ["math", "science", "english", "history", "computer_science"]
PASS_MARK = 40

# 1. LOAD & INSPECT -----------------------------------------------------------
df = pd.read_csv(DATA_FILE)
print("Shape:", df.shape)
print(df.head(), "\n")
df.info()
print("\n", df.describe().round(2), "\n")

# 2. MISSING VALUES -----------------------------------------------------------
missing = df.isnull().sum()
print("Missing values per column:\n", missing[missing > 0], "\n")
for col in SUBJECTS + ["attendance_pct"]:
    df[col] = df[col].fillna(df[col].median())  # median is robust to outliers
assert df.isnull().sum().sum() == 0

# 3. AVERAGES -----------------------------------------------------------------
df["total"] = df[SUBJECTS].sum(axis=1)
df["average"] = df[SUBJECTS].mean(axis=1).round(2)
class_avg = pd.Series(np.mean(df[SUBJECTS].to_numpy(), axis=0), index=SUBJECTS).round(2)
print("Class average per subject:\n", class_avg, "\n")

# 4. GRADES -------------------------------------------------------------------
conditions = [df["average"] >= 90, df["average"] >= 80, df["average"] >= 70,
              df["average"] >= 60, df["average"] >= 50, df["average"] >= PASS_MARK]
df["grade"] = np.select(conditions, ["O", "A+", "A", "B", "C", "D"], default="F")
grade_order = ["O", "A+", "A", "B", "C", "D", "F"]
grade_counts = df["grade"].value_counts().reindex(grade_order, fill_value=0)
print("Grade distribution:\n", grade_counts, "\n")

# 5. INSIGHTS -----------------------------------------------------------------
top5 = df.nlargest(5, "average")[["name", "average", "grade"]]
bottom5 = df.nsmallest(5, "average")[["name", "average", "grade"]]
strongest, weakest = class_avg.idxmax(), class_avg.idxmin()
pass_pct = (df[SUBJECTS].min(axis=1) >= PASS_MARK).mean() * 100
gender_avg = df.groupby("gender")["average"].mean().round(2)
corr_att = df["attendance_pct"].corr(df["average"])
corr_study = df["study_hours_per_week"].corr(df["average"])
subject_corr = df[SUBJECTS].corr().round(2)

print("Top 5:\n", top5, "\n\nBottom 5:\n", bottom5, "\n")
print(f"Strongest subject: {strongest} ({class_avg[strongest]})")
print(f"Weakest subject:   {weakest} ({class_avg[weakest]})")
print(f"Pass percentage (>= {PASS_MARK} in every subject): {pass_pct:.1f}%")
print("Average by gender:\n", gender_avg, "\n")
print(f"Correlation attendance vs average:  {corr_att:.2f}")
print(f"Correlation study hours vs average: {corr_study:.2f}\n")

# 6. CHARTS -------------------------------------------------------------------
plt.style.use("seaborn-v0_8-whitegrid")

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(class_avg.index.str.replace("_", " ").str.title(), class_avg.values, color="#4C72B0")
ax.bar_label(bars, fmt="%.1f")
ax.set(title="Class Average per Subject", ylabel="Average score", ylim=(0, 100))
fig.tight_layout(); fig.savefig(CHART_DIR / "subject_averages.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["average"], bins=12, color="#55A868", edgecolor="white")
ax.axvline(df["average"].mean(), color="red", linestyle="--", label=f"Mean = {df['average'].mean():.1f}")
ax.set(title="Distribution of Student Averages", xlabel="Average score", ylabel="Students")
ax.legend(); fig.tight_layout(); fig.savefig(CHART_DIR / "average_distribution.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(7, 7))
nonzero = grade_counts[grade_counts > 0]
ax.pie(nonzero, labels=nonzero.index, autopct="%1.1f%%", startangle=90)
ax.set_title("Grade Distribution")
fig.tight_layout(); fig.savefig(CHART_DIR / "grade_distribution.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(9, 5))
ax.boxplot([df[s] for s in SUBJECTS], tick_labels=[s.replace("_", " ").title() for s in SUBJECTS])
ax.set(title="Score Spread by Subject", ylabel="Score")
fig.tight_layout(); fig.savefig(CHART_DIR / "subject_boxplot.png", dpi=150); plt.close(fig)

fig, ax = plt.subplots(figsize=(8, 5))
ax.scatter(df["study_hours_per_week"], df["average"], alpha=0.7, color="#C44E52")
m, b = np.polyfit(df["study_hours_per_week"], df["average"], 1)
xs = np.linspace(df["study_hours_per_week"].min(), df["study_hours_per_week"].max(), 100)
ax.plot(xs, m * xs + b, color="black", label=f"Trend (r = {corr_study:.2f})")
ax.set(title="Study Hours vs Average Score", xlabel="Study hours per week", ylabel="Average score")
ax.legend(); fig.tight_layout(); fig.savefig(CHART_DIR / "study_hours_vs_score.png", dpi=150); plt.close(fig)

# 7. SAVE RESULTS & SUMMARY ---------------------------------------------------
df.to_csv("students_processed.csv", index=False)
summary = f"""STUDENT PERFORMANCE SUMMARY
Students analysed: {len(df)}
Class average: {df['average'].mean():.2f}
Strongest subject: {strongest} ({class_avg[strongest]}); weakest: {weakest} ({class_avg[weakest]})
Pass percentage: {pass_pct:.1f}%
Top performer: {top5.iloc[0]['name']} ({top5.iloc[0]['average']})
Attendance vs score correlation: {corr_att:.2f}
Study hours vs score correlation: {corr_study:.2f}
"""
Path("summary.txt").write_text(summary)
print(summary)
print("Charts saved in ./charts, processed data in students_processed.csv")
