# =========================================================
# CAMPUSIQ - Student Performance Intelligence System
# =========================================================
# Features:
# • Student Registration
# • Grade Evaluation
# • Scholarship Prediction
# • Risk Detection
# • Course Fee Calculation
# • Student Search & Sorting
# • CSV File Storage
# • Exception Handling
# • Directory Scanning
# • Analytics using NumPy, Pandas, Matplotlib
# =========================================================

import os
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# FILE NAME
# =========================================================

FILE_NAME = "students.csv"

# =========================================================
# COURSE FEES
# =========================================================

COURSE_FEES = {
    "Python": 5000,
    "Data Science": 7000,
    "AI": 8000,
    "Cyber Security": 6000,
    "Cloud Computing": 6500
}

# =========================================================
# STUDENT CLASS
# =========================================================

class Student:

    def __init__(self, sid, name, age, course, marks, attendance):

        self.sid = sid
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks
        self.attendance = attendance

    # -----------------------------------------------------

    def calculate_grade(self):

        if self.marks >= 90:
            return "A+"

        elif self.marks >= 75:
            return "A"

        elif self.marks >= 60:
            return "B"

        elif self.marks >= 50:
            return "C"

        return "Fail"

    # -----------------------------------------------------

    def scholarship_status(self):

        if self.marks >= 85 and self.attendance >= 90:
            return "Eligible"

        return "Not Eligible"

    # -----------------------------------------------------

    def risk_status(self):

        if self.marks < 40 or self.attendance < 60:
            return "At Risk"

        return "Safe"

    # -----------------------------------------------------

    def calculate_fee(self):

        return COURSE_FEES.get(self.course, 0)

    # -----------------------------------------------------

    def to_list(self):

        return [
            self.sid,
            self.name,
            self.age,
            self.course,
            self.marks,
            self.attendance,
            self.calculate_grade(),
            self.scholarship_status(),
            self.risk_status(),
            self.calculate_fee()
        ]


# =========================================================
# CREATE FILE IF NOT EXISTS
# =========================================================

def create_file():

    if not os.path.exists(FILE_NAME):

        with open(FILE_NAME, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "ID",
                "Name",
                "Age",
                "Course",
                "Marks",
                "Attendance",
                "Grade",
                "Scholarship",
                "Risk",
                "Fee"
            ])


# =========================================================
# REGISTER STUDENT
# =========================================================

def register_student():

    try:

        print("\n========== REGISTER STUDENT ==========")

        sid = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        age = int(input("Enter Age: "))

        print("\nAvailable Courses:")
        for course in COURSE_FEES:
            print("-", course)

        course = input("Enter Course Name: ")

        if course not in COURSE_FEES:
            print("Invalid course selected.")
            return

        marks = float(input("Enter Marks (0-100): "))
        attendance = float(input("Enter Attendance %: "))

        if marks < 0 or marks > 100:
            print("Invalid marks.")
            return

        if attendance < 0 or attendance > 100:
            print("Invalid attendance.")
            return

        student = Student(
            sid,
            name,
            age,
            course,
            marks,
            attendance
        )

        with open(FILE_NAME, "a", newline="") as file:

            writer = csv.writer(file)
            writer.writerow(student.to_list())

        print("\nStudent Registered Successfully!")

        print("----------------------------------")
        print("Grade:", student.calculate_grade())
        print("Scholarship:", student.scholarship_status())
        print("Risk Status:", student.risk_status())
        print("Course Fee:", student.calculate_fee())
        print("----------------------------------")

    except ValueError:
        print("Invalid input. Please enter correct data.")


# =========================================================
# DISPLAY STUDENTS
# =========================================================

def display_students():

    try:

        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No records found.")
            return

        print("\n========== STUDENT RECORDS ==========\n")
        print(df.to_string(index=False))

    except FileNotFoundError:
        print("Student file not found.")


# =========================================================
# SEARCH STUDENT
# =========================================================

def search_student():

    try:

        df = pd.read_csv(FILE_NAME)

        sid = int(input("Enter Student ID to Search: "))

        result = df[df["ID"] == sid]

        if result.empty:
            print("Student not found.")

        else:
            print("\n========== STUDENT FOUND ==========\n")
            print(result.to_string(index=False))

    except Exception as e:
        print("Error:", e)


# =========================================================
# SORT STUDENTS
# =========================================================

def sort_students():

    try:

        df = pd.read_csv(FILE_NAME)

        print("\n1. Sort by Marks")
        print("2. Sort by Name")

        choice = input("Enter choice: ")

        if choice == "1":

            sorted_df = df.sort_values(by="Marks", ascending=False)

        elif choice == "2":

            sorted_df = df.sort_values(by="Name")

        else:
            print("Invalid choice.")
            return

        print("\n========== SORTED RECORDS ==========\n")
        print(sorted_df.to_string(index=False))

    except Exception as e:
        print("Error:", e)


# =========================================================
# STUDENT ANALYTICS
# =========================================================

def analytics():

    try:

        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No data available.")
            return

        marks = np.array(df["Marks"])

        print("\n========== ANALYTICS ==========")

        print("Class Average:", round(np.mean(marks), 2))
        print("Highest Marks:", np.max(marks))
        print("Lowest Marks:", np.min(marks))

        pass_percent = (
            len(df[df["Marks"] >= 50]) / len(df)
        ) * 100

        print("Pass Percentage:", round(pass_percent, 2), "%")

        topper = df.loc[df["Marks"].idxmax()]

        print("Topper:", topper["Name"])

        # -------------------------------------------------
        # BAR GRAPH
        # -------------------------------------------------

        plt.figure(figsize=(10, 5))

        plt.bar(
            df["Name"],
            df["Marks"],
            color="royalblue"
        )

        plt.title("Student Performance Analysis")
        plt.xlabel("Students")
        plt.ylabel("Marks")

        plt.grid(axis='y', linestyle='--', alpha=0.5)

        plt.show()

        # -------------------------------------------------
        # PIE CHART
        # -------------------------------------------------

        grade_counts = df["Grade"].value_counts()

        plt.figure(figsize=(7, 7))

        plt.pie(
            grade_counts,
            labels=grade_counts.index,
            autopct='%1.1f%%',
            startangle=90
        )

        plt.title("Grade Distribution")

        plt.show()

    except Exception as e:
        print("Analytics Error:", e)


# =========================================================
# DIRECTORY SCANNING
# =========================================================

def scan_directory():

    try:

        path = input("Enter Directory Path: ")

        files = os.listdir(path)

        print("\n========== FILES ==========")

        for file in files:
            print(file)

    except FileNotFoundError:
        print("Directory not found.")

    except PermissionError:
        print("Permission denied.")

    except Exception as e:
        print("Error:", e)


# =========================================================
# DELETE STUDENT
# =========================================================

def delete_student():

    try:

        df = pd.read_csv(FILE_NAME)

        sid = int(input("Enter Student ID to Delete: "))

        if sid not in df["ID"].values:
            print("Student not found.")
            return

        df = df[df["ID"] != sid]

        df.to_csv(FILE_NAME, index=False)

        print("Student deleted successfully.")

    except Exception as e:
        print("Error:", e)


# =========================================================
# TOP PERFORMERS
# =========================================================

def top_performers():

    try:

        df = pd.read_csv(FILE_NAME)

        top = df.sort_values(
            by="Marks",
            ascending=False
        ).head(5)

        print("\n========== TOP PERFORMERS ==========\n")

        print(top[
            ["Name", "Marks", "Grade"]
        ].to_string(index=False))

    except Exception as e:
        print("Error:", e)


# =========================================================
# MAIN MENU
# =========================================================

def menu():

    print("\n")
    print("================================================")
    print("      CAMPUSIQ - PERFORMANCE INTELLIGENCE")
    print("================================================")

    print("1. Register Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Sort Students")
    print("5. Delete Student")
    print("6. Top Performers")
    print("7. Student Analytics")
    print("8. Directory Scanner")
    print("9. Exit")

    print("================================================")


# =========================================================
# MAIN PROGRAM
# =========================================================

create_file()

while True:

    menu()

    choice = input("Enter your choice: ")

    # -----------------------------------------------------

    if choice == "1":
        register_student()

    # -----------------------------------------------------

    elif choice == "2":
        display_students()

    # -----------------------------------------------------

    elif choice == "3":
        search_student()

    # -----------------------------------------------------

    elif choice == "4":
        sort_students()

    # -----------------------------------------------------

    elif choice == "5":
        delete_student()

    # -----------------------------------------------------

    elif choice == "6":
        top_performers()

    # -----------------------------------------------------

    elif choice == "7":
        analytics()

    # -----------------------------------------------------

    elif choice == "8":
        scan_directory()

    # -----------------------------------------------------

    elif choice == "9":

        print("\nThank You for Using CampusIQ")
        print("Exiting Program...\n")

        break

    # -----------------------------------------------------

    else:
        print("Invalid choice. Please try again.")
