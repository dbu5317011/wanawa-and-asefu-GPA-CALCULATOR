from students.studentsservice import add_student, list_students
from courses.coursesservice import add_course, list_courses
from results.resultsservice import add_result, calculate_gpa, list_results

students_list = []
courses_list = []
results_dict = {}

while True:
    print("\n--- GPA Calculator Menu ---")
    print("1. Add Student")
    print("2. List Students")
    print("3. Add Course")
    print("4. List Courses")
    print("5. Add Result")
    print("6. List Results")
    print("7. Calculate GPA")
    print("0. Exit")
    
    choice = input("Enter your choice: ")

    if choice == "1":
        add_student('name')
    elif choice == "2":
        list_students()
    elif choice == "3":
        add_course(courses_list)
    elif choice == "4":
        list_courses(courses_list)
    elif choice == "5":
        student_id = input("Enter student ID: ")
        course_code = input("Enter course ID: ")
        grade = input("Enter grade (A-F): ").upper()
        add_result(results_dict, student_id, course_code, grade)
    elif choice == "6":
        list_results(results_dict, students_list, courses_list)
    elif choice == "7":
        student_id = input("Enter student ID: ")
        gpa = calculate_gpa(results_dict, student_id)
        print(f"Student GPA: {gpa:.2f}")
    elif choice == "0":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")



