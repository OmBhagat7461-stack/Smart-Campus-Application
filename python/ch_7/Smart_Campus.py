# =========================================================
# SMART CAMPUS INFORMATION SYSTEM
# Mini Project - Python Programming Laboratory
# =========================================================

import os
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# GLOBAL DATA
# ---------------------------------------------------------

students = []
courses = []
student_ids = []
academic_file = "student_records.txt"


# ---------------------------------------------------------
# Q1 - STUDENT REGISTRATION & GRADE EVALUATION
# ---------------------------------------------------------

def register_student():
    print("\n===== STUDENT REGISTRATION =====")

    name = input("Enter Student Name: ")
    sid = int(input("Enter Student ID: "))
    marks = float(input("Enter Exam Score: "))

    if marks >= 90:
        grade = "A"
        remark = "Excellent"
    elif marks >= 75:
        grade = "B"
        remark = "Very Good"
    elif marks >= 60:
        grade = "C"
        remark = "Good"
    elif marks >= 40:
        grade = "D"
        remark = "Average"
    else:
        grade = "F"
        remark = "Needs Improvement"

    student = {
        "id": sid,
        "name": name,
        "marks": marks,
        "grade": grade
    }

    students.append(student)
    student_ids.append(sid)

    print("\nStudent Registered Successfully!")
    print("Grade:", grade)
    print("Remark:", remark)


# ---------------------------------------------------------
# Q2 - COURSE ENROLLMENT MANAGEMENT
# ---------------------------------------------------------

def course_enrollment():
    print("\n===== COURSE ENROLLMENT =====")

    max_courses = 5

    for i in range(max_courses):

        course = input("Enter Course Name: ")

        if course == "":
            print("Invalid Course Name!")
            continue

        credit = int(input("Enter Course Credit: "))

        courses.append((course, credit))

        choice = input("Add another course? (y/n): ")

        if choice.lower() == 'n':
            break

    print("\nCourses Added Successfully!")
    print(courses)


# ---------------------------------------------------------
# Q3 - STUDENT RECORD MANAGEMENT
# ---------------------------------------------------------

def student_record_management():

    print("\n===== STUDENT RECORD MANAGEMENT =====")

    event1 = {"Ananya", "Rahul", "Kiran", "Megha"}
    event2 = {"Rahul", "Megha", "Vikram"}

    common = event1.intersection(event2)

    print("Participants in Event 1:", event1)
    print("Participants in Event 2:", event2)
    print("Common Participants:", common)

    print("\nRegistered Student Records:")
    for s in students:
        print(s)


# ---------------------------------------------------------
# Q4 - SORTING AND SEARCHING
# ---------------------------------------------------------

def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        for j in range(0, n - i - 1):

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def linear_search(arr, key):

    for i in range(len(arr)):
        if arr[i] == key:
            return i

    return -1


def binary_search(arr, key):

    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == key:
            return mid

        elif arr[mid] < key:
            low = mid + 1

        else:
            high = mid - 1

    return -1


def sorting_searching():

    print("\n===== SORTING & SEARCHING =====")

    sorted_ids = bubble_sort(student_ids.copy())

    print("Sorted Student IDs:", sorted_ids)

    key = int(input("Enter Student ID to Search: "))

    l_result = linear_search(sorted_ids, key)
    b_result = binary_search(sorted_ids, key)

    if l_result != -1:
        print("Linear Search: Student ID Found")
    else:
        print("Linear Search: Student ID Not Found")

    if b_result != -1:
        print("Binary Search: Student ID Found")
    else:
        print("Binary Search: Student ID Not Found")


# ---------------------------------------------------------
# Q5 - FEE CALCULATION
# ---------------------------------------------------------

def calculate_fee(tuition, hostel=0, transport=0):

    total = tuition + hostel + transport
    return total


def fee_management():

    print("\n===== FEE CALCULATION =====")

    tuition = float(input("Enter Tuition Fee: "))
    hostel = float(input("Enter Hostel Fee: "))
    transport = float(input("Enter Transportation Fee: "))

    total = calculate_fee(tuition, hostel, transport)

    print("Total Payable Fee =", total)


# ---------------------------------------------------------
# Q6 - FILE HANDLING
# ---------------------------------------------------------

def file_handling():

    print("\n===== FILE HANDLING =====")

    with open(academic_file, "w") as file:

        for s in students:
            file.write(
                f"{s['id']} | {s['name']} | {s['marks']} | {s['grade']}\n"
            )

    print("Student Records Stored Successfully!")

    print("\nStored Records:")

    with open(academic_file, "r") as file:
        data = file.read()
        print(data)


# ---------------------------------------------------------
# Q7 - DIRECTORY SCANNING
# ---------------------------------------------------------

class InvalidDirectoryError(Exception):
    pass


def directory_scanner():

    print("\n===== DIRECTORY SCANNER =====")

    path = input("Enter Directory Path: ")

    try:

        if not os.path.exists(path):
            raise InvalidDirectoryError("Directory Does Not Exist!")

        print("\nFiles and Folders:\n")

        for root, dirs, files in os.walk(path):

            print("Folder:", root)

            for f in files:
                print("File:", f)

    except InvalidDirectoryError as e:
        print("Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)


# ---------------------------------------------------------
# Q8 - PERFORMANCE ANALYTICS
# ---------------------------------------------------------

def run_analytics():
    csv_file = "student_performance.csv"
    
    # Auto-generate a dummy CSV file if it doesn't exist yet to guarantee execution
    if not os.path.exists(csv_file):
        dummy_data = {
            "Name": ["Amit", "Rahul", "Priya", "Sneha", "Kiran"],
            "Math": [88, 72, 95, 61, 84],
            "Science": [92, 81, 89, 70, 78],
            "English": [79, 85, 91, 65, 88]
        }
        pd.DataFrame(dummy_data).to_csv(csv_file, index=False)
        print(f"[Info] Generated a sample data sheet '{csv_file}' for analysis.")

    try:
        # 1. Pandas Operations
        df = pd.read_csv(csv_file)
        print("\n--- Student Dataset (Pandas Dataframe) ---")
        print(df)
        
        # 2. NumPy Operations
        subjects = ["Math", "Science", "English"]
        num_matrix = df[subjects].to_numpy()
        
        print("\n--- Class performance Statistics (NumPy) ---")
        averages = np.mean(num_matrix, axis=0)
        for i, sub in enumerate(subjects):
            print(f"Average score in {sub}: {averages[i]:.1f}")
            
        # 3. Matplotlib Visual Chart
        print("\n[Visualizer] Generating chart window...")
        plt.figure(figsize=(6, 4))
        plt.bar(subjects, averages, color=['skyblue', 'lightgreen', 'coral'])
        plt.title("Class Averages Overview")
        plt.ylabel("Scores")
        plt.ylim(0, 100)
        plt.show()
        
    except Exception as e:
        print(f"Analytics Pipeline Error: {e}")


# ---------------------------------------------------------
# MAIN APPLICATION DASHBOARD
# ---------------------------------------------------------

def main():

    while True:

        print("\n===================================")
        print(" SMART CAMPUS INFORMATION SYSTEM ")
        print("===================================")

        print("1. Student Registration")
        print("2. Course Enrollment")
        print("3. Student Record Management")
        print("4. Sorting and Searching")
        print("5. Fee Calculation")
        print("6. File Handling")
        print("7. Directory Scanner")
        print("8. Performance Analytics")
        print("9. Exit")

        choice = input("\nEnter Your Choice: ")

        if choice == '1':
            register_student()

        elif choice == '2':
            course_enrollment()

        elif choice == '3':
            student_record_management()

        elif choice == '4':
            sorting_searching()

        elif choice == '5':
            fee_management()

        elif choice == '6':
            file_handling()

        elif choice == '7':
            directory_scanner()

        elif choice == '8':
            performance_analytics()

        elif choice == '9':
            print("\nThank You!")
            break

        else:
            print("Invalid Choice!")


# ---------------------------------------------------------
# PROGRAM EXECUTION
# ---------------------------------------------------------

main()