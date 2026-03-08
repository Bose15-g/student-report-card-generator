from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Database Configuration
import os
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'student_reports.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class StudentReport(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(50), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    maths = db.Column(db.Integer, nullable=False)
    physics = db.Column(db.Integer, nullable=False)
    chemistry = db.Column(db.Integer, nullable=False)
    english = db.Column(db.Integer, nullable=False)
    hindi = db.Column(db.Integer, nullable=False)
    average = db.Column(db.Float, nullable=False)
    grade = db.Column(db.String(10), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<StudentReport {self.name}>'

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "Fail"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/report", methods=["POST"])
def report():
    student_id = request.form["id"]
    name = request.form["name"]

    try:
        maths = int(request.form["maths"])
        physics = int(request.form["physics"])
        chemistry = int(request.form["chemistry"])
        english = int(request.form["english"])
        hindi = int(request.form["hindi"])
    except ValueError:
        return render_template("error.html", error="All marks must be valid numbers"), 400

    # Validate marks are between 0 and 100
    marks = {"Maths": maths, "Physics": physics, "Chemistry": chemistry, "English": english, "Hindi": hindi}
    invalid_marks = [subject for subject, mark in marks.items() if mark < 0 or mark > 100]

    if invalid_marks:
        error_message = f"Invalid marks for {', '.join(invalid_marks)}. Marks must be between 0 and 100."
        return render_template("error.html", error=error_message), 400

    # Validate student ID and name are not empty
    if not student_id.strip() or not name.strip():
        return render_template("error.html", error="Student ID and Name cannot be empty."), 400

    total = maths + physics + chemistry + english + hindi
    avg = round(total / 5, 2)

    grade = calculate_grade(avg)

    # Save to database
    new_report = StudentReport(
        student_id=student_id,
        name=name,
        maths=maths,
        physics=physics,
        chemistry=chemistry,
        english=english,
        hindi=hindi,
        average=avg,
        grade=grade
    )
    db.session.add(new_report)
    db.session.commit()

    return render_template(
        "report.html",
        id=student_id,
        name=name,
        maths=maths,
        physics=physics,
        chemistry=chemistry,
        english=english,
        hindi=hindi,
        avg=avg,
        grade=grade
    )

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/all-reports")
def all_reports():
    reports = StudentReport.query.all()
    return render_template("all_reports.html", reports=reports)

@app.route("/delete/<int:report_id>", methods=["POST"])
def delete_report(report_id):
    report = StudentReport.query.get_or_404(report_id)
    db.session.delete(report)
    db.session.commit()
    return redirect(url_for("all_reports"))

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)