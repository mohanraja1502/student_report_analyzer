"""Part 4 (NumPy), Part 5 (Pandas) and Part 6 (EDA and statistics)."""
import numpy as np
import pandas as pd

from core import SUBJECTS, calculate_grade

SUBJECTS = list(SUBJECTS)


def iqr_limits(series):
    q1, q3 = series.quantile([0.25, 0.75])
    gap = 1.5 * (q3 - q1)
    return q1 - gap, q3 + gap


def explore(df):
    print("\n===== PART 5/6: FIRST LOOK AT RAW DATA =====")
    print(df.head().to_string())
    print(df.tail().to_string())
    df.info()
    print(df.describe().round(2).to_string())
    print("\nShape:", df.shape)
    print("\nData types:\n", df.dtypes, sep="")
    print("\nUnique counts:\n", df.nunique(), sep="")
    print("\nDuplicate rows:", df.duplicated().sum())
    print("\nMissing values BEFORE cleaning:\n", df.isna().sum(), sep="")


def clean(raw):
    df = raw.drop_duplicates().reset_index(drop=True)
    df["Name"] = df["Name"].str.strip().str.title()
    df["Gender"] = df["Gender"].str.strip().str.title().fillna("Unknown")
    df["Parental_Education"] = df["Parental_Education"].fillna("Unknown")
    df["Extracurricular"] = df["Extracurricular"].fillna("No Activity")

    # Impossible study hours (negative or above 40 a week) are treated as missing
    hours = df["Study_Hours_Per_Week"]
    df["Study_Hours_Per_Week"] = hours.where(hours.between(0, 40))

    # Extreme Statistics marks are capped to the IQR limits
    low, high = iqr_limits(df["Statistics"])
    extreme = ~df["Statistics"].between(low, high)
    print(f"\nStatistics outliers capped: {extreme.sum()} (limits {low:.1f} to {high:.1f})")
    df["Statistics"] = df["Statistics"].clip(low, high)

    # Fill missing numbers with the median (not affected much by outliers)
    for col in ["Attendance_Pct", "Study_Hours_Per_Week"] + SUBJECTS:
        df[col] = df[col].fillna(df[col].median())

    df["Exam_Date"] = pd.to_datetime(df["Exam_Date"], format="%d-%m-%Y")

    df["Total"] = df[SUBJECTS].sum(axis=1).round(2)
    df["Average"] = df[SUBJECTS].mean(axis=1).round(2)
    df["Grade"] = df["Average"].apply(calculate_grade)
    # A student passes only if every subject is 40 or more
    df["Result"] = np.where((df[SUBJECTS] >= 40).all(axis=1), "Pass", "Fail")
    df["At_Risk"] = (df["Average"] < 40) | (df["Attendance_Pct"] < 65)
    print("\nMissing values AFTER cleaning:", int(df.isna().sum().sum()))
    return df


def numpy_tasks(df):
    print("\n===== PART 4: NUMPY =====")
    marks = df[SUBJECTS].to_numpy()
    print("Shape:", marks.shape, "| Dimensions:", marks.ndim)
    print("Reshaped to 1D:", marks.reshape(-1).shape)
    print("First two students as 1 x 10:", marks[:2].reshape(1, 10))
    for name, func in (("Mean", np.mean), ("Max", np.max), ("Min", np.min)):
        print(f"{name} per subject (axis=0):", func(marks, axis=0).round(2))
        print(f"{name} per student (axis=1, first 5):", func(marks, axis=1)[:5].round(2))
    grace = np.minimum(marks + 5, 100)  # broadcasting, capped at 100
    print("Before grace:", marks[0], "\nAfter grace :", grace[0])


def pandas_tasks(df, departments):
    print("\n===== PART 5: PANDAS ANALYSIS =====")
    print("Top 10 students:")
    print(df.nlargest(10, "Total")[["Student_ID", "Name", "Department", "Total", "Grade"]]
          .to_string(index=False))
    for column in ("Department", "Section", "Gender"):
        print(f"\nAverage marks by {column}:")
        print(df.groupby(column)["Average"].agg(["count", "mean", "max", "min"]).round(2))
    merged = df.merge(departments, on="Department", how="left")
    print("\nMerged with department info:")
    print(merged[["Name", "Department", "HOD", "Block"]].head().to_string(index=False))


def statistics_tasks(df):
    print("\n===== PART 6: STATISTICS =====")
    cols = ["Study_Hours_Per_Week", "Attendance_Pct", "Average"]
    print("Correlation:\n", df[cols].corr().round(3), sep="")
    print("\nCovariance:\n", df[cols].cov().round(3), sep="")
    for col in cols:
        s = df[col]
        print(f"\n{col}: mean={s.mean():.2f}, median={s.median():.2f}, "
              f"mode={s.mode()[0]:.2f}, variance={s.var():.2f}, std={s.std():.2f}")
        print("  percentiles 25/50/75/90:",
              s.quantile([0.25, 0.5, 0.75, 0.9]).round(2).tolist())


def build_summary(df):
    subject_means = df[SUBJECTS].mean()
    dept_means = df.groupby("Department")["Average"].mean()
    return {
        "total_students": len(df),
        "overall_average": round(float(df["Average"].mean()), 2),
        "pass_count": int((df["Result"] == "Pass").sum()),
        "fail_count": int((df["Result"] == "Fail").sum()),
        "at_risk_count": int(df["At_Risk"].sum()),
        "best_department": dept_means.idxmax(),
        "weakest_subject": subject_means.idxmin(),
        "department_averages": dept_means.round(2).to_dict(),
        "subject_averages": subject_means.round(2).to_dict(),
        "grade_counts": {k: int(v) for k, v in df["Grade"].value_counts().items()},
        "top_student": df.loc[df["Total"].idxmax(), "Student_ID"],
    }
