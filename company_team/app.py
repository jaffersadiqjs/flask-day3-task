from flask import Flask, render_template

app = Flask(__name__)

@app.route('/team')
def team():
    team_members = [
        {"name": "Alice", "role": "Team Lead", "photo": "ceo.jpg"},
        {"name": "Bob", "role": "Developer", "photo": "member.jpg"}
    ]
    return render_template("team.html", team=team_members)

if __name__ == "__main__":
    app.run(debug=True)
