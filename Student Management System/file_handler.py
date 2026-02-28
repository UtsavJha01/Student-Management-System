from student import Student
import os

student_data = "students.txt"


class FileHandler:

    @staticmethod
    def add_student(student):
        with open(student_data, "a") as file:
            file.write(student.to_string())

    @staticmethod
    def get_all_students():
        students = []
        if not os.path.exists(student_data):
            return students
        with open(student_data, "r") as file:
            for line in file:
                students.append(Student.from_string(line))
        return students

    @staticmethod
    def save_all_students(students):
       
        with open(student_data, "w") as file:
            for student in students:
                file.write(student.to_string())