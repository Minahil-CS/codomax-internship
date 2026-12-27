"""Student Grade Analyzer: marks input, totals, grades, pass/fail and reports."""

SUBJECTS = ["Math", "English", "Programming", "Physics", "Statistics"]
PASS_MARK = 50


def get_marks(subject):
    while True:
        try:
            marks = float(input(f"  {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
        except ValueError:
            pass
        print("  Please enter a number from 0 to 100.")


def grade(average):
    for limit, letter in [(85, "A"), (70, "B"), (60, "C"), (50, "D")]:
        if average >= limit:
            return letter
    return "F"


def analyze(name, marks):
    total = sum(marks.values())
    average = total / len(marks)
    failed = [s for s, m in marks.items() if m < PASS_MARK]
    return {"name": name, "marks": marks, "total": total, "average": average,
            "grade": "F" if failed else grade(average), "failed": failed}


def report(s):
    print(f"\n--- Report: {s['name']} ---")
    for subject, marks in s["marks"].items():
        print(f"{subject:<12} {marks:>6.1f}")
    print(f"Total: {s['total']:.1f}/{len(s['marks']) * 100}")
    print(f"Average: {s['average']:.2f}%  Grade: {s['grade']}")
    print("Result:", "FAIL (" + ", ".join(s["failed"]) + ")" if s["failed"] else "PASS")


def main():
    students = []
    while True:
        name = input("\nStudent name (blank to finish): ").strip()
        if not name:
            break
        student = analyze(name, {s: get_marks(s) for s in SUBJECTS})
        students.append(student)
        report(student)
    if students:
        top = max(students, key=lambda s: s["average"])
        passed = sum(not s["failed"] for s in students)
        class_avg = sum(s["average"] for s in students) / len(students)
        print("\n=== Class Summary ===")
        print(f"Students: {len(students)}  Passed: {passed}  Failed: {len(students) - passed}")
        print(f"Class average: {class_avg:.2f}%")
        print(f"Topper: {top['name']} ({top['average']:.2f}%)")


if __name__ == "__main__":
    main()
