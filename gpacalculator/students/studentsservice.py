# studentsservice.py
students = {}

def add_student(student_id, name):
    students[student_id] = {"name": name}

def list_students():
    return students


