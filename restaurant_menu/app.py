from flask import Flask, render_template

app = Flask(__name__)

@app.route('/menu')
def menu():
    menu_data = {
        "Starters": [
            {"name": "Tomato Soup", "available": True, "image": "soup.jpg"},
            {"name": "Spring Rolls", "available": False, "image": "soup.jpg"}
        ],
        "Main Course": [
            {"name": "Pasta Alfredo", "available": True, "image": "pasta.jpg"}
        ],
        "Desserts": [
            {"name": "Chocolate Cake", "available": True, "image": "cake.jpg"}
        ]
    }
    return render_template("menu.html", menu=menu_data)

if __name__ == "__main__":
    app.run(debug=True)
