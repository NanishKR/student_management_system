from flask import Flask,Blueprint,render_template,request,url_for,redirect
from teacher.teacher_db import add_student_details

teacher_bp=Blueprint("teacher",__name__)

@teacher_bp.route("/dashboard",methods=["POST","GET"])
def dashboard():
    if request.method=="POST":
        student_name=request.form.get("student_name")
        sub1=request.form.get("sub1")
        sub2=request.form.get("sub2")
        sub3=request.form.get("sub3")

        user = add_student_details(student_name,sub1,sub2,sub3)
        return redirect(url_for("teacher.dashboard"))

    return render_template("teacher.html")


