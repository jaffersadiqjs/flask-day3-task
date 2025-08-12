from flask import Flask, render_template

app = Flask(__name__)

@app.route('/products')
def products():
    products_list = [
        {"name": "Laptop", "price": 75000, "in_stock": True, "image": "laptop.jpg"},
        {"name": "Smartphone", "price": 25000, "in_stock": False, "image": "phone.jpg"}
    ]
    return render_template("products.html", products=products_list)

if __name__ == "__main__":
    app.run(debug=True)
