import csv
import os
FILE_NAME="students.csv"
def load_students():
    students=[]
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME,"r",newline="") as file:
            reader=csv.DictReader(file)
            for row in reader:
                student={
                    "name":row["name"],
                    "age":int(row["age"]),
                    "marks":float(row["marks"]),
                    "subjects":row["subjects"].split(",")
                }
                students.append(student)
    return students

def save_students(students):
    with open(FILE_NAME,"w",newline="") as file:
        fieldnames=["name","age","marks","subjects"]
        writer=csv.DictWriter(file,fieldnames=fieldnames)
        writer.writeheader()
    for student in students:
            writer.writerow({
                "name":student["name"],
                "age":student["age"],
                "marks":student["marks"],
                "subjects":",".join(student["subjects"])
            })

def add_student(students):
    print("\n.....Add Student.....")
    name=input("Enter student name:")
    age=int(input("Enter age:"))
    marks=float(input("Enter Marks:"))
    subjects=input("Enter subjects seperated by commas:").split(",")

    student={
        "name":name,
        "age":age,
        "marks":marks,
        "subjects":[sub.strip() for sub in subjects]   
    }
    students.append(student)
    save_students(students)
    print("Student Added Successfully")

def view_students(students):
    print("\n.....Student Records.....")
    
    if not students:
        print("No Records Found")
        return
    
    for index,student in enumerate(students,start=1):
        print(f"\nStudent {index}")
        print("Name:",student["name"])
        print("Age:",student["age"])
        print("Marks:",student["marks"])
        print("Subjects:",",".join(student["subjects"]))

def search_student(students):
    name=input("Enter name to search").lower()
    found=False

    for student in students:
        if student["name"].lower()==name:
            print("\nStudent Found:")
            print(student)
            found=True
            break
    if not found:
        print("Student not Found")

def edit_student(students):
    name=input("Enter student name to edit:").lower()

    for student in students:
        if student["name"].lower()==name:
            print("Enter new details:")

            student["age"]=int(input("New age:"))
            student["marks"]=float(input("Enter New marks:"))
            student["subjects"]=input("New subjects:").split(",")

            save_students(students)
            print("Record Updated Successfully!..")
            return
    print("Student not Found")

def delete_student(students):
    name=input("Enter student name to delete:").lower()
    for student in students:
        if student['name'].lower()==name:
            students.remove(student)
            save_students(students)
            print("Student deleted Successfully")
    print("Student not Found")

def menu():
    students=load_students()
    print("1.Add Student")
    print("2.View Students")
    print("3.Search student")
    print("4.Edit Student")
    print("5.Delete Student")
    print("6.Exit")
    while True:
        choice=(input("Enter your choice:"))
        if choice=="1":
            add_student(students)
        elif choice=="2":
            view_students(students)
        elif choice=="3":
            search_student(students)
        elif choice=="4":
            edit_student(students)
        elif choice=="5":
            delete_student(students)
        elif choice=="6":
            print("Exiting Program")
            break
        else:
            print("Invalid Choice...Try Again!")
menu()