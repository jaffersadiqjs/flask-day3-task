from flask import Flask, render_template

app = Flask(__name__)

movies_data = [
    {"title": "Inception", "poster": "movie1.jpg", "new_release": False, "rating": 5},
    {"title": "Avatar 2", "poster": "movie1.jpg", "new_release": True, "rating": 4}
]

@app.route('/movies')
def movies():
    return render_template("movies.html", movies=movies_data)

if __name__ == "__main__":
    app.run(debug=True)
