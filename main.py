"""Run the whole project:  python main.py   (add --no-menu to skip the menu)"""
import sys

import analysis
import charts
import core
import loader


def main():
    core.demo()

    print("\n===== PART 3: LOADING FILES =====")
    raw = loader.read_csv("student_performance.csv")
    departments = loader.read_csv("department_info.csv")
    if raw is None or departments is None:
        return

    analysis.explore(raw)
    df = analysis.clean(raw)
    analysis.numpy_tasks(df)
    analysis.pandas_tasks(df, departments)
    analysis.statistics_tasks(df)
    loader.save_results(df, analysis.build_summary(df))

    charts.outlier_plots(raw)
    charts.dashboard(df)
    charts.report(df)
    print("Saved dashboard, box plots and report in the outputs folder")

    if "--no-menu" not in sys.argv:
        core.menu(df)


if __name__ == "__main__":
    main()
