# Student Grades Database
# -----------------------
# A simple application dedicated towards managing a list
# of students. Users may add, view, and find students by ID, as well
# as retrieve all student information upon ending the program via file.

from prettytable import PrettyTable

# The Student class stores basic information
# about a student, such as their full name, student ID, 
# and grade point average.
class Student:
    def __init__(self, first, last, sId, gpa):
        self.first_name = first
        self.last_name = last
        self.studentId = sId
        self.gpa = gpa

# Prompts the user for basic information about a student, appending
# the student to the roster if the GPA falls within 0.0-5.0.
def addStudent(students):
    while True:
        first = input("\nStudent First Name: ")
        last = input("Student Last Name: ")
        
        studentId = int(input("Student ID: "))
        gpa = float(input("GPA: "))
        
        if gpa > 5.0 or gpa < 0.0:
            print("\nPlease enter a valid GPA! (0.0 - 5.0)")
            print("-------------------------------------")
            continue
        
        students.append(Student(first, last, studentId, gpa))
        break

    print("\nStudent successfully entered!")
    print("-----------------------------")

# If the roster is not empty, the function displays an 
# organized table of each student's basic information.
def viewRoster(students):
    if not students:
        print("\nRoster is empty!")
        print("----------------")
        return
    
    table = PrettyTable()
    table.field_names = ["First", "Last", "ID", "GPA"]
    for s in students:
        table.add_row([s.first_name, s.last_name, s.studentId, s.gpa])
    print("\n", table)

# Prompts the user for a student ID; if the student is found, the
# program will ask if the user would like to remove the student from the
# roster; otherwise a brief not-found message is printed.
def findStudent(students):
    sId = int(input("\nEnter Student ID: "))
    for s in students:
        if s.studentId == sId:
            print("\nFound", s.first_name + "!")
            
            print("\nWould you like to delete this student from the roster?")
            choice = input("Select a choice (Y/N)? ")
            if choice[0].upper() == "Y":
                students.remove(s)
                print(f"\n{s.first_name} {s.last_name} removed.")
            return
    print("\nStudent not found.")

# Creates a new file called "roster.txt" on the user's computer,
# extracting all student-related data from the program for external use.
def saveToFile(students):
    with open("roster.txt", "w") as f:
        f.write("First,Last,ID,GPA\n")
        for s in students:
            f.write(f"{s.first_name},{s.last_name},{s.studentId},{s.gpa}\n")

# Displays a list of options for the user to choose from
# relating to the program.
def menu():
    print("\n\t1. Add to Roster ")
    print("\t2. View Roster")
    print("\t3. Find Student")
    print("\t4. Quit")
    return int(input("\nSelect a choice: "))

# The main function communicates with the user to appropriately determine
# which function to call until the user selects the "Quit" option.
def main():
    students = []
    choice = 0
    
    print("Student Grades Database")
    print("-----------------------")
    
    while choice != 4:
        try:
            choice = menu()
            
            match choice:
                case 1:
                    addStudent(students)
                case 2:
                    viewRoster(students)
                case 3:
                    findStudent(students)
                case 4:
                    saveToFile(students)
        except ValueError:
            print("\nInput Error! Please enter a valid input.")
            print("----------------------------------------")
    
    print("\nGoodbye!")

# Initialization
main()