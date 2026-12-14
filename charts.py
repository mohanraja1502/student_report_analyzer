"""Part 7: outlier plots, 2x3 dashboard and the one-page report image."""
import textwrap

import matplotlib
matplotlib.use("Agg")  # save images without opening windows
import matplotlib.pyplot as plt

from core import SUBJECTS
from loader import OUTPUT

SUBJECTS = list(SUBJECTS)


def outlier_plots(raw):
    """Box plots of the raw data, so outliers are visible before cleaning."""
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for ax, col in zip(axes, ["Study_Hours_Per_Week", "Statistics"]):
        ax.boxplot(raw[col].dropna())
        ax.set_title(f"{col} (before cleaning)")
    fig.tight_layout()
    fig.savefig(OUTPUT / "outliers_boxplot.png", dpi=150)
    plt.close(fig)


def dashboard(df):
    fig, ax = plt.subplots(2, 3, figsize=(18, 10))
    fig.suptitle("Student Performance Dashboard", fontsize=20, fontweight="bold")

    dept = df.groupby("Department")["Average"].mean().sort_values(ascending=False)
    bars = ax[0, 0].bar(dept.index, dept.values, color="steelblue")
    ax[0, 0].bar_label(bars, fmt="%.1f")
    ax[0, 0].set(title="Average Marks by Department", ylabel="Marks")

    ax[0, 1].hist(df["Average"], bins=20, color="seagreen", edgecolor="white")
    ax[0, 1].set(title="Distribution of Average", xlabel="Average", ylabel="Students")

    ax[0, 2].scatter(df["Study_Hours_Per_Week"], df["Average"], alpha=0.5, color="darkorange")
    ax[0, 2].set(title="Study Hours vs Average", xlabel="Hours per week", ylabel="Average")

    ax[1, 0].boxplot([df[s] for s in SUBJECTS], tick_labels=SUBJECTS)
    ax[1, 0].set(title="Marks by Subject", ylabel="Marks")

    grades = df["Grade"].value_counts().reindex(["A+", "A", "B", "C", "D", "F"]).dropna()
    wedges, _ = ax[1, 1].pie(grades, startangle=90)
    ax[1, 1].legend(wedges, [f"{g}: {n / len(df):.1%}" for g, n in grades.items()],
                    loc="center left", bbox_to_anchor=(0.9, 0.5))
    ax[1, 1].set_title("Grade Distribution")

    by_date = df.groupby("Exam_Date")["Average"].mean()
    ax[1, 2].plot(by_date.index.strftime("%d %b"), by_date.values, marker="o", color="purple")
    ax[1, 2].set(title="Average Marks by Exam Date", ylabel="Average")
    ax[1, 2].tick_params(axis="x", rotation=45)

    fig.tight_layout()
    fig.savefig(OUTPUT / "dashboard.png", dpi=150)
    plt.close(fig)


def insights(df):
    """Build the five insights from the data, so the numbers are never typed by hand."""
    low = df[df["Attendance_Pct"] < 65]["Average"]
    ok = df[df["Attendance_Pct"] >= 65]["Average"]
    r_att = df["Attendance_Pct"].corr(df["Average"])
    r_hrs = df["Study_Hours_Per_Week"].corr(df["Average"])
    dept = df.groupby("Department")["Average"].mean().sort_values(ascending=False)
    subj = df[SUBJECTS].mean().sort_values()
    net = df.groupby("Internet_Access")["Average"].mean()
    diff = net["Yes"] - net["No"]
    risk = df["At_Risk"].sum()
    return [
        ("Attendance vs marks",
         f"Students with attendance below 65% average {low.mean():.1f}, against "
         f"{ok.mean():.1f} for the rest. Correlation with Average is {r_att:.2f} for "
         f"attendance and {r_hrs:.2f} for study hours."),
        ("Best department",
         f"{dept.index[0]} leads with an average of {dept.iloc[0]:.1f}; {dept.index[-1]} "
         f"is lowest at {dept.iloc[-1]:.1f}."),
        ("Weakest subject",
         f"{subj.index[0]} has the lowest mean ({subj.iloc[0]:.1f}), while "
         f"{subj.index[-1]} has the highest ({subj.iloc[-1]:.1f})."),
        ("Internet access",
         f"Students with internet average {net['Yes']:.1f} and those without "
         f"{net['No']:.1f}, a difference of {diff:+.1f} marks. This is an association, "
         f"not proof of cause."),
        ("At-risk students",
         f"{risk} students ({risk / len(df):.1%}) have average below 40 or attendance "
         f"below 65%. They should be given mentoring first."),
    ]


def report(df):
    """One A4 page saved as a PNG image."""
    fig = plt.figure(figsize=(8.27, 11.69))
    fig.text(0.5, 0.955, "Student Performance Analyzer", ha="center",
             fontsize=20, fontweight="bold", color="navy")
    fig.text(0.5, 0.93, "One-Page Project Report", ha="center", fontsize=12)
    passed = (df["Result"] == "Pass").mean()
    fig.text(0.08, 0.89, textwrap.fill(
        f"Objective: clean and analyse the marks of {len(df)} students using Python, "
        f"NumPy, Pandas and Matplotlib. Overall average: {df['Average'].mean():.1f}. "
        f"Pass rate (40+ in every subject): {passed:.1%}.", 88), va="top", fontsize=10)
    fig.text(0.08, 0.848, textwrap.fill(
        "Cleaning: removed duplicate rows, standardised Gender, filled missing numbers "
        "with the median, replaced impossible study hours, capped extreme Statistics "
        "marks (IQR) and converted Exam_Date to dates.", 88), va="top", fontsize=10)

    fig.text(0.08, 0.770, "Key Insights", fontsize=14, fontweight="bold", color="navy")
    y = 0.743
    for number, (title, text) in enumerate(insights(df), start=1):
        body = textwrap.fill(text, 88)
        fig.text(0.08, y, f"{number}. {title}", va="top", fontsize=11, fontweight="bold")
        fig.text(0.10, y - 0.019, body, va="top", fontsize=10)
        y -= 0.035 + 0.016 * (body.count("\n") + 1)

    fig.text(0.08, 0.37, textwrap.fill(
        "Conclusion: study hours show the strongest link with marks. Support at-risk "
        "students, give extra practice in the weakest subject and encourage regular "
        "study and attendance.", 88), va="top", fontsize=10)

    charts = [("Department", df.groupby("Department")["Average"].mean(), [0.09, 0.07, 0.38, 0.23]),
              ("Subject", df[SUBJECTS].mean(), [0.57, 0.07, 0.38, 0.23])]
    for name, values, position in charts:
        ax = fig.add_axes(position)
        bars = ax.bar(values.index, values.values, color="steelblue")
        ax.bar_label(bars, fmt="%.1f", fontsize=8)
        ax.set_title(f"Average by {name}", fontsize=11)
        ax.set_ylim(0, 80)
        ax.tick_params(labelsize=8, axis="y")
        ax.tick_params(labelsize=8, axis="x", rotation=30)

    fig.savefig(OUTPUT / "project_report.png", dpi=200)
    plt.close(fig)
