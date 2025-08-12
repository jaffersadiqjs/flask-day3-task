from flask import Flask, render_template

app = Flask(__name__)

@app.route('/blogs')
def blogs():
    blogs_list = [
        {"title": "Learning Flask", "author": "John", "snippet": "Flask is a micro web framework...", "featured": True, "image": "blog.jpg"},
        {"title": "Python Tips", "author": "Sara", "snippet": "Here are some Python tricks...", "featured": False, "image": "blog.jpg"}
    ]
    return render_template("blogs.html", blogs=blogs_list)

if __name__ == "__main__":
    app.run(debug=True)
