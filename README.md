# Student Performance Data Analysis

A Python project that analyses student academic performance using **NumPy**, **Pandas** and **Matplotlib**.
Built as part of the Codomax Digital Solutions internship (Module 01, Week 1).

## Objectives
- Load student marks from a CSV file
- Detect and handle missing values
- Calculate totals, averages and letter grades
- Find performance insights (top/bottom students, strongest/weakest subjects, correlations)
- Visualise the results with charts

## Tools
Python 3.10+, NumPy, Pandas, Matplotlib (VS Code / Google Colab)

## Project structure
```
├── analysis.py              # main script
├── students.csv             # sample dataset (80 students, includes missing values)
├── students_processed.csv   # output: cleaned data with total, average, grade
├── summary.txt              # output: key findings
├── charts/                  # output: saved PNG charts
├── requirements.txt
└── README.md
```

## How to run
```bash
pip install -r requirements.txt
python analysis.py
```
Charts are saved to `charts/`, and results print to the console.

## Method
1. **Load and inspect** with `head()`, `info()`, `describe()`.
2. **Missing values:** counted with `isnull().sum()` and filled with the column median (robust to outliers).
3. **Metrics:** total and average per student (Pandas); class average per subject (NumPy).
4. **Grading** via `np.select`: O ≥ 90, A+ ≥ 80, A ≥ 70, B ≥ 60, C ≥ 50, D ≥ 40, F below 40.
5. **Insights:** rankings, pass percentage, gender comparison, correlations.
6. **Charts:** bar, histogram, pie, box plot, scatter with trend line.

## Key findings (sample dataset)
- Class average is about **70.9**; **English** is the strongest subject (74.0) and **Math** the weakest (66.7).
- **97.5%** of students passed every subject (pass mark 40).
- Study hours show a strong positive correlation with average score (r ≈ 0.77), and attendance a moderate one (r ≈ 0.64).
- Most students fall in grades A and B.

## Charts
| | |
|---|---|
| ![Subject averages](charts/subject_averages.png) | ![Distribution](charts/average_distribution.png) |
| ![Grades](charts/grade_distribution.png) | ![Box plot](charts/subject_boxplot.png) |
| ![Study hours](charts/study_hours_vs_score.png) | |

## Note on the data
`students.csv` is a synthetic dataset created for this project. You can swap in any CSV with the same
columns (for example a Kaggle "Students Performance" dataset) by editing `DATA_FILE` and `SUBJECTS` in `analysis.py`.

## Future improvements
- Interactive dashboard (Streamlit)
- Predict final scores with a simple regression model
- Per-subject grade breakdowns
