from flask import Flask, render_template

app = Flask(__name__)

jobs_data = [
    {"title": "Software Developer", "company": "TechCorp", "remote": True, "logo": "company1.png"},
    {"title": "UI/UX Designer", "company": "DesignPro", "remote": False, "logo": "company1.png"}
]

@app.route('/jobs')
def jobs():
    return render_template("jobs.html", jobs=jobs_data)

if __name__ == "__main__":
    app.run(debug=True)
