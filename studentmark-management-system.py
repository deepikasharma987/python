
# STUDENT MARKS MANAGEMENT SYSTEM
#This project makes the work easier by allowing users to:
#- Enter student names and roll numbers.
# Enter marks in five subjects.
#- Calculate total marks automatically.
#- Calculate percentage.
#- Determine students' grades.
#- Check whether students have passed or failed.
#- Display student result reports.

students = []  #Creating an empty list

def add_student():   #Creating the add_student() function
    print("\n--- Add Student Details ---")


#Taking student information
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    marks = []  #Creating a marks list

    for i in range(1, 6):  #Using a for loop
        
        #Taking marks from the users
        while True:
            mark = float(input(f"Enter marks of subject {i}: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Marks must be between 0 and 100.")

    total = sum(marks)  #Calculating total and percentage
    percentage = total / 5
    
    
#Using if-elif-else for grades
    if percentage >= 80:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 40:
        grade = "C"
    else:
        grade = "F"

#Checking pass or fail
    if min(marks) >= 40:
        result = "Pass"
    else:
        result = "Fail"

#Creating a student dictionary
    student = {
        "name": name,
        "roll": roll,
        "marks": marks,
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "result": result
    }
#Adding student information
    students.append(student) 

    print("\nStudent added successfully!")

#Displaying student records
def display_students():
    print("\n--- Student Report ---")

    if not students:
        print("No student records found.")
        return

#Using a for loop to display records
    for student in students:
        print("\nName:", student["name"])
        print("Roll Number:", student["roll"])
        print("Marks:", student["marks"])
        print("Total:", student["total"], "/ 500")
        print("Percentage:", student["percentage"], "%")
        print("Grade:", student["grade"])
        print("Result:", student["result"])

#Creating the main function
def main():
    while True:
        print("\n==============================")
        print(" STUDENT MARKS MANAGEMENT")
        print("==============================")
        print("1. Add Student")
        print("2. Display Student Report")
        print("3. Exit")

#Using if-elif-else
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


main()
