# gpacalculator/results/resultsservice.py

results = {}  # student_id -> {course_code: grade}

def add_result(results_dict, student_id, course_code, grade):
    """Add or update a student's grade for a course."""
    if student_id not in results_dict:
        results_dict[student_id] = {}
    results_dict[student_id][course_code] = grade.upper()


def calculate_gpa(results_dict, student_id):
    """Calculate GPA for a student based on grades."""
    grade_points = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}

    if student_id not in results_dict or not results_dict[student_id]:
        return 0  # No results yet

    total_points = sum(grade_points.get(g.upper(), 0) for g in results_dict[student_id].values())
    return total_points / len(results_dict[student_id])


def list_results(results_dict, students_list, courses_list):
    """Display all results with student names and course names."""
    if not results_dict:
        print("No results yet.")
        return

    for student_id, course_grades in results_dict.items():
        student_name = next((s['name'] for s in students_list if s['id'] == student_id), "Unknown")
        for course_code, grade in course_grades.items():
            course_name = next((c['name'] for c in courses_list if c['id'] == course_code), "Unknown")
            print(f"Student: {student_name} | Course: {course_name} | Grade: {grade}")





