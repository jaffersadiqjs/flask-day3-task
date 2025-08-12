from flask import Flask, render_template

app = Flask(__name__)

projects_data = [
    {"title": "Portfolio Website", "description": "A personal portfolio built with Flask."},
    {"title": "E-Commerce Store", "description": "A simple online shop with cart functionality."},
    {"title": "Blog Platform", "description": "A multi-user blogging system."}
]

@app.route('/')
def home():
    return render_template(
        "home.html",
        name="Jaffer Sadiq",
        skills=["Python", "Flask", "HTML", "CSS", "JavaScript"],
        available_for_hire=True
    )

@app.route('/about')
def about():
    return render_template("about.html", name="Jaffer Sadiq")

@app.route('/projects')
def projects():
    return render_template("projects.html", projects=projects_data)

@app.route('/contact')
def contact():
    return render_template("contact.html", email="jaffer@example.com")

if __name__ == "__main__":
    app.run(debug=True)
