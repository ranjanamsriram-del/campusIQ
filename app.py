from flask import Flask, render_template, request, redirect
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import csv
import os

app = Flask(__name__)

FILE_NAME = "students.csv"

COURSE_FEES = {
    "Python": 5000,
    "Data Science": 7000,
    "AI": 8000,
    "Cyber Security": 6000,
    "Cloud Computing": 6500
}

# =====================================================
# CREATE CSV FILE
# =====================================================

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

# =====================================================
# HOME PAGE
# =====================================================

@app.route('/')
def home():

    return render_template('index.html')

# =====================================================
# REGISTER STUDENT
# =====================================================

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        sid = request.form['sid']
        name = request.form['name']
        age = request.form['age']
        course = request.form['course']

        marks = float(request.form['marks'])
        attendance = float(request.form['attendance'])

        # ---------------------------------------------
        # GRADE
        # ---------------------------------------------

        if marks >= 90:
            grade = "A+"

        elif marks >= 75:
            grade = "A"

        elif marks >= 60:
            grade = "B"

        elif marks >= 50:
            grade = "C"

        else:
            grade = "Fail"

        # ---------------------------------------------
        # SCHOLARSHIP
        # ---------------------------------------------

        if marks >= 85 and attendance >= 90:
            scholarship = "Eligible"

        else:
            scholarship = "Not Eligible"

        # ---------------------------------------------
        # RISK STATUS
        # ---------------------------------------------

        if marks < 40 or attendance < 60:
            risk = "At Risk"

        else:
            risk = "Safe"

        fee = COURSE_FEES.get(course, 0)

        with open(FILE_NAME, "a", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                sid,
                name,
                age,
                course,
                marks,
                attendance,
                grade,
                scholarship,
                risk,
                fee
            ])

        return redirect('/students')

    return render_template(
        'register.html',
        courses=COURSE_FEES.keys()
    )

# =====================================================
# DISPLAY STUDENTS
# =====================================================

@app.route('/students')
def students():

    df = pd.read_csv(FILE_NAME)

    students_data = df.to_dict(orient='records')

    return render_template(
        'students.html',
        students=students_data
    )

# =====================================================
# SEARCH STUDENT
# =====================================================

@app.route('/search', methods=['GET', 'POST'])
def search():

    result = None

    if request.method == 'POST':

        sid = int(request.form['sid'])

        df = pd.read_csv(FILE_NAME)

        result = df[df["ID"] == sid]

        if not result.empty:

            result = result.to_dict(orient='records')

    return render_template(
        'search.html',
        result=result
    )

# =====================================================
# SORT STUDENTS
# =====================================================

@app.route('/sort/<sort_type>')
def sort_students(sort_type):

    df = pd.read_csv(FILE_NAME)

    if sort_type == "marks":

        sorted_df = df.sort_values(
            by="Marks",
            ascending=False
        )

    else:

        sorted_df = df.sort_values(
            by="Name"
        )

    students_data = sorted_df.to_dict(
        orient='records'
    )

    return render_template(
        'students.html',
        students=students_data
    )

# =====================================================
# DELETE STUDENT
# =====================================================

@app.route('/delete/<int:sid>')
def delete_student(sid):

    df = pd.read_csv(FILE_NAME)

    df = df[df["ID"] != sid]

    df.to_csv(FILE_NAME, index=False)

    return redirect('/students')

# =====================================================
# TOP PERFORMERS
# =====================================================

@app.route('/topper')
def topper():

    df = pd.read_csv(FILE_NAME)

    top_students = df.sort_values(
        by="Marks",
        ascending=False
    ).head(5)

    top_students = top_students.to_dict(
        orient='records'
    )

    return render_template(
        'topper.html',
        students=top_students
    )

# =====================================================
# ANALYTICS
# =====================================================

@app.route('/analytics')
def analytics():

    df = pd.read_csv(FILE_NAME)

    if df.empty:

        return "No data available."

    marks = np.array(df["Marks"])

    average_marks = round(np.mean(marks), 2)

    highest_marks = np.max(marks)

    lowest_marks = np.min(marks)

    pass_percent = round(
        (
            len(df[df["Marks"] >= 50])
            / len(df)
        ) * 100,
        2
    )

    topper = df.loc[df["Marks"].idxmax()]

    topper_name = topper["Name"]

    # =================================================
    # BAR GRAPH
    # =================================================

    plt.figure(figsize=(10, 5))

    plt.bar(
        df["Name"],
        df["Marks"]
    )

    plt.title("Student Performance Analysis")

    plt.xlabel("Students")

    plt.ylabel("Marks")

    plt.tight_layout()

    plt.savefig(
        "static/graphs/bar_chart.png"
    )

    plt.close()

    # =================================================
    # PIE CHART
    # =================================================

    grade_counts = df["Grade"].value_counts()

    plt.figure(figsize=(7, 7))

    plt.pie(
        grade_counts,
        labels=grade_counts.index,
        autopct='%1.1f%%'
    )

    plt.title("Grade Distribution")

    plt.savefig(
        "static/graphs/pie_chart.png"
    )

    plt.close()

    return render_template(
        'analytics.html',
        average=average_marks,
        highest=highest_marks,
        lowest=lowest_marks,
        pass_percent=pass_percent,
        topper=topper_name
    )

# =====================================================
# DIRECTORY SCANNER
# =====================================================

@app.route('/scan', methods=['GET', 'POST'])
def scan():

    files = None

    if request.method == 'POST':

        path = request.form['path']

        try:

            files = os.listdir(path)

        except:

            files = ["Invalid Directory"]

    return render_template(
        'scan.html',
        files=files
    )

# =====================================================

if __name__ == '__main__':

    app.run(debug=True)