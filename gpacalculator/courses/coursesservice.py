# gpacalculator/courses/coursesservice.py

def add_course(courses):
    """Register a new course and add it to the courses list."""
    print("\n--- Register New Course ---")
    cid = input("Course ID: ")

    # Check for duplicate ID
    if any(c['id'] == cid for c in courses):
        print("Error: Course ID already exists!")
        return

    name = input("Course Name: ")

    try:
        credit = float(input("Credit Hour: "))
    except ValueError:
        print("Invalid input! Credit hour must be a number.")
        return

    courses.append({
        "id": cid,
        "name": name,
        "credit": credit
    })

    print("Course added successfully!")


def list_courses(courses):
    """Display all courses."""
    print("\n--- Course List ---")
    if not courses:
        print("No courses yet.")
        return

    for c in sorted(courses, key=lambda x: x['id']):
        print(f"ID: {c['id']}  |  {c['name']}  |  Credit: {c['credit']}")


def find_course(course_id, courses):
    """Find and return a course by ID."""
    for c in courses:
        if c["id"] == course_id:
            return c
    return None


