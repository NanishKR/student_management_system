from flask import Flask, render_template, request, redirect, url_for,Blueprint

student_bp=Blueprint("student",__name__)

@student_bp.route("/dashboard")
def dashboard():
    return "hi i m student"

