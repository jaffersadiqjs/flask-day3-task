from flask import Flask, render_template

app = Flask(__name__)

@app.route('/result')
def result():
    student_name = "Jaffer Sadiq"
    subjects = [
        {"name": "Math", "marks": 92},
        {"name": "Science", "marks": 85},
        {"name": "English", "marks": 78},
        {"name": "History", "marks": 88}
    ]
    grade = "A"
    return render_template("result.html", name=student_name, subjects=subjects, grade=grade)

if __name__ == "__main__":
    app.run(debug=True)
