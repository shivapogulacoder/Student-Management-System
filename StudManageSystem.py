import json
import os

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {"id": self.student_id, "name": self.name, "grade": self.grade}


class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = []
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                self.students = json.load(f)

    def save_students(self):
        with open(self.filename, "w") as f:
            json.dump(self.students, f, indent=4)

    def add_student(self, student):
        # Validation: unique ID
        if any(s["id"] == student.student_id for s in self.students):
            print("Error: Student ID must be unique!")
            return
        self.students.append(student.to_dict())
        self.save_students()
        print(f"Student {student.name} added successfully.")

    def update_student(self, student_id, name=None, grade=None):
        for s in self.students:
            if s["id"] == student_id:
                if name: s["name"] = name
                if grade: s["grade"] = grade
                self.save_students()
                print("Student updated successfully.")
                return
        print("Student not found.")

    def delete_student(self, student_id):
        for s in self.students:
            if s["id"] == student_id:
                self.students.remove(s)
                self.save_students()
                print("Student deleted successfully.")
                return
        print("Student not found.")

    def list_students(self):
        if not self.students:
            print("No students found.")
            return
        print("\n--- Student Records ---")
        print("{:<10} {:<15} {:<5}".format("ID", "Name", "Grade"))
        for s in self.students:
            print("{:<10} {:<15} {:<5}".format(s["id"], s["name"], s["grade"]))
        print()

def main():
    manager = StudentManager()

    while True:
        print("\n1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            sid = input("Enter ID: ")
            name = input("Enter Name: ")
            grade = input("Enter Grade: ")
            manager.add_student(Student(sid, name, grade))

        elif choice == "2":
            sid = input("Enter ID to update: ")
            name = input("Enter new Name (leave blank to skip): ")
            grade = input("Enter new Grade (leave blank to skip): ")
            manager.update_student(sid, name if name else None, grade if grade else None)

        elif choice == "3":
            sid = input("Enter ID to delete: ")
            manager.delete_student(sid)

        elif choice == "4":
            manager.list_students()

        elif choice == "5":
            print("Exiting program...")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
