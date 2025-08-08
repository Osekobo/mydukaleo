# First we import a Flask class which helps us create a web app object.
from flask import Flask, render_template, request, redirect, url_for

import psycopg2

# crete an object.  This enables us to define routes and give our application HTTP capabilities.__name__ is passed as an argument as Flask needs it to know where to look for the templates, static files and so on.
app = Flask(__name__)

# creates a new database session after entering the correct credentials and returns a new connection instance
conn = psycopg2.connect(user="postgres", password="12039",
                        host="localhost", port="5432", database="mydukaleo")

# execute database commands and queries, send commands and receive data from the databse.
cur = conn.cursor()


# to tell Flask what url should trigger which function. we use route() decorator to bind a function to a URL
@app.route('/')
def home():
    return render_template("index.html")

# getting a product from database


@app.route('/products')
def products():
    cur.execute("SELECT * FROM products")
    records = cur.fetchall()

    return render_template('products.html', records=records)


# getting a sale from database
@app.route('/sales')
def sales():
    cur.execute("SELECT * FROM SALES")
    sale = cur.fetchall()
    return render_template("sales.html", sale=sale)

# adding a product to the database


@app.route("/add_product", methods=["GET", "POST"])
def added_products():
    if request.method == "POST":
        name = request.form.get("prod_name")
        bp = request.form["buy-price"]
        sp = request.form["sell_price"]
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO products (product_name,buying_price,selling_price) VALUES(%s, %s, %s)", (name, bp, sp))
        conn.commit()
        return redirect(url_for('products'))


# make sale
@app.route("/make_sale", methods=["GET", "POST"])
def make_sale():
    if request.method == "POST":

        # error here
        pod = request.form["pid"]
        quantity = request.form["qty"]
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Sales (pid, quantity, created_at) VALUES (%s, %s, now())", (pod, quantity))
        conn.commit()
        return redirect(url_for("sales"))


@app.route("/dashboard")
def dashboard():
    data = [("cups", 29), ("forks", 10), ("hoodies", 12),
            ("t-shirts", 8), ("mugs", 22)]
    labels = [row[0] for row in data]
    values = [row[1] for row in data]
    return render_template('dashboard.html', labels=labels, values=values)


if __name__ == "__main__":
    app.run(debug=True)


# slide 46
