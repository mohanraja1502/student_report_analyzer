# Student Performance Analyzer

## How to run (Python 3.9+)
    pip install -r requirements.txt
    python main.py              # full analysis, then the menu
    python main.py --no-menu    # analysis only

Charts need Matplotlib 3.9 or newer (`pip install -U matplotlib`).

## Files
| File | Covers |
|---|---|
| core.py | Parts 1-2: basics, comprehensions, functions, OOP, menu |
| loader.py | Part 3: CSV/JSON and exception handling |
| analysis.py | Parts 4-6: NumPy, Pandas, EDA, statistics |
| charts.py | Part 7: dashboard, box plots, one-page report |
| main.py | Runs everything in order |
| data/ | Input CSV files |
| outputs/ | cleaned_students.csv, summary.json, dashboard.png, outliers_boxplot.png, project_report.png, console_output.txt |

## Choices made (be ready to explain these)
- Missing numbers: filled with the median.
- Study hours below 0 or above 40: treated as missing, then filled.
- Statistics outliers: capped to the IQR limits.
- Pass: at least 40 in every subject. Grade: based on the average.
- At risk: average below 40 or attendance below 65%.

The optional Pass/Fail prediction extension is not included.
