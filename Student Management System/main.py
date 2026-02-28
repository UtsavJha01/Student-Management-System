from student import Student
from file_handler import FileHandler


class StudentManagementSystem:

    def menu(self):
        
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

    def add_student(self):
        reg_no = input("Enter reg No: ")
        name = input("Enter Name: ")
        age = input("Enter Age: ")
        course = input("Enter Course: ")

        student = Student(reg_no, name, age, course)
        FileHandler.add_student(student)

        print("✅ Student Added Successfully!")

    def view_students(self):
        students = FileHandler.get_all_students()

        if not students:
            print("⚠ No Records Found!")
            return

        print("\n--- Student List ---")
        for student in students:
            print(f"reg: {student.reg_no} | Name: {student.name} | Age: {student.age} | Course: {student.course}")

    def search_student(self):
        reg_no = input("Enter reg No to Search: ")
        students = FileHandler.get_all_students()

        for student in students:
            if student.reg_no == reg_no:
                print(f"Found: {student.reg_no} | {student.name} | {student.age} | {student.course}")
                return

        print("❌ Student Not Found")

    def update_student(self):
        reg_no = input("Enter reg No to Update: ")
        students = FileHandler.get_all_students()

        for student in students:
            if student.reg_no == reg_no:
                student.name = input("Enter New Name: ")
                student.age = input("Enter New Age: ")
                student.course = input("Enter New Course: ")

                FileHandler.save_all_students(students)
                print("✅ Student Updated Successfully!")
                return

        print("❌ Student Not Found")

    def delete_student(self):
        reg_no = input("Enter reg No to Delete: ")
        students = FileHandler.get_all_students()

        updated_students = [s for s in students if s.reg_no != reg_no]

        if len(updated_students) == len(students):
            print("❌ Student Not Found")
        else:
            FileHandler.save_all_students(updated_students)
            print("✅ Student Deleted Successfully!")

    def run(self):
        while True:
            self.menu()
            choice = input("Enter Choice: ")

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.view_students()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.update_student()
            elif choice == "5":
                self.delete_student()
            elif choice == "6":
                print("Exiting... Goodbye 👋")
                break
            else:
                print("Invalid Choice!")


if __name__ == "__main__":
    system = StudentManagementSystem()
    system.run()