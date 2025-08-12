from flask import Flask, render_template

app = Flask(__name__)

books_data = [
    {"name": "Python Basics", "author": "John Doe", "cover": "book1.jpg"},
    {"name": "Flask in Action", "author": "Jane Smith", "cover": "book2.jpg"},
    {"name": "Mastering Web Development", "author": "Alex Brown", "cover": "book3.jpg"}
]

@app.route('/books')
def books():
    return render_template("books.html", books=books_data)

if __name__ == "__main__":
    app.run(debug=True)
