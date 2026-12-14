"""Part 1 and Part 2: Python basics, functions and OOP."""

SUBJECTS = ("Math", "Python", "Statistics", "DBMS", "English")  # tuple

# Five sample records: a list of dictionaries (names are deliberately untidy)
SAMPLE = [
    {"id": "T001", "name": "  asha kumar ", "dept": "CS", "marks": (82, 91, 76, 88, 79)},
    {"id": "T002", "name": "RAVI SELVAM", "dept": "IT", "marks": (55, 62, 48, 59, 66)},
    {"id": "T003", "name": "meena raj  ", "dept": "ECE", "marks": (35, 44, 38, 41, 52)},
    {"id": "T004", "name": " john peter", "dept": "CS", "marks": (90, 95, 89, 92, 85)},
    {"id": "T005", "name": "Divya Mohan", "dept": "Commerce", "marks": (68, 72, 61, 70, 77)},
]


def calculate_grade(marks, pass_mark=40):
    """Return a letter grade for a mark out of 100."""
    if marks < pass_mark:
        return "F"
    elif marks >= 85:
        return "A+"
    elif marks >= 75:
        return "A"
    elif marks >= 60:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "D"


def average(*marks):
    """Average of any number of marks."""
    return sum(marks) / len(marks) if marks else 0


class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name.strip().title()
        self._marks = list(marks)  # "private" by convention

    def get_average(self):
        return average(*self._marks)

    def get_remark(self):
        return "Passed" if min(self._marks) >= 40 else "Needs improvement"


class TopperStudent(Student):
    def get_remark(self):  # overrides the parent method (polymorphism)
        return "Outstanding performer"


def demo():
    print("\n===== PART 1: PYTHON CORE =====")
    for record in SAMPLE:
        name = record["name"].strip().title()
        parts = name.split()
        print(f"{record['id']}  {name:12}  first name: {parts[0]:6}  initials: "
              f"{''.join(p[0] for p in parts)}  short: {name[:5]}")

    high = [r["id"] for r in SAMPLE if average(*r["marks"]) > 75]  # list comprehension
    departments = {r["dept"] for r in SAMPLE}                      # set comprehension
    totals = {r["id"]: sum(r["marks"]) for r in SAMPLE}            # dict comprehension
    print("Average above 75 :", high)
    print("Unique departments:", sorted(departments))
    print("Totals by ID      :", totals)

    print("\n===== PART 2: FUNCTIONS AND OOP =====")
    print("Default argument :", calculate_grade(45))
    print("Keyword arguments:", calculate_grade(marks=45, pass_mark=50))
    print("*args average    :", average(70, 80, 90))
    averages = list(map(lambda r: average(*r["marks"]), SAMPLE))
    passed = list(filter(lambda r: min(r["marks"]) >= 40, SAMPLE))
    print("map()            :", averages)
    print("filter() passed  :", [r["id"] for r in passed])

    for r in SAMPLE:
        cls = TopperStudent if average(*r["marks"]) >= 85 else Student
        s = cls(r["id"], r["name"], r["marks"])
        print(f"{s.name:12} {s.get_average():5.1f}  {s.get_remark()}")


def menu(df):
    """Menu-driven program working on the cleaned data."""
    while True:
        print("\n--- MENU ---\n1. Find student by ID\n2. Top 5 students\n"
              "3. Count by department\n4. Exit")
        try:
            choice = input("Enter choice: ").strip()
            if choice == "1":
                sid = input("Student ID (e.g. S1017): ").strip().upper()
                row = df[df["Student_ID"] == sid]
                if row.empty:
                    print("Student not found.")
                    continue
                r = row.iloc[0]
                print(f"{r['Name']} | {r['Department']}-{r['Section']} | "
                      f"Average {r['Average']} | Grade {r['Grade']} | {r['Result']}")
            elif choice == "2":
                top = df.nlargest(5, "Total")
                print(top[["Student_ID", "Name", "Department", "Total"]].to_string(index=False))
            elif choice == "3":
                print(df["Department"].value_counts().to_string())
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Invalid choice, try again.")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
