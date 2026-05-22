from flask import Flask, render_template, request, redirect, url_for
from teacher.staff_dashboard import teacher_bp
from teacher.teacher_db import get_Admin_details

from student.student_dashboard import student_bp
from student.student_db import get_student_marks

app = Flask(__name__)
app.register_blueprint(teacher_bp,url_prefix="/teacher")
app.register_blueprint(student_bp,url_prefix="/student")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/teacher", methods=["GET", "POST"])
def teacher():
    if request.method=="POST":
        teacher_name=request.form.get("teacher_name")
        teacher_password=request.form.get("teacher_password")

        admin_details=get_Admin_details(teacher_name)
        if teacher_name==admin_details[1] and teacher_password==admin_details[2]:
            return redirect(url_for("teacher.dashboard"))
        else:
            return "incorrect details"

@app.route("/student",methods=["GET","POST"])
def student():
    if request.method=="POST":
        student_name = request.form.get("student_name")
        student_email=request.form.get("student_email")

        student_details= get_student_marks(student_name)
        total=0
        for student_mark in range(len(student_details)):
            if student_mark != 0 and student_mark != 1:
                total+=int(student_details[student_mark])
        percentage=total/300*100

        return render_template("student.html",students=student_details,percentage=percentage,total=total)

    return "Error Occured"


if __name__=="__main__":
    app.run(debug=True)

