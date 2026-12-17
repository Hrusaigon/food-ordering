from flask import Flask, render_template, request, session
import os, sqlite3

current_folder = os.getcwd() # current working directory

app = Flask(__name__, template_folder=current_folder, static_folder=current_folder)

app.config["SECRET_KEY"] = "qwoiujderw34e56ty7uijq2345678uhgfd1234890[P;'.,/MN BCFXDSE56789POKL;M]"

@app.route("/")
def default():
    if not "cart" in session:
        session["cart"] = {}
    return render_template("default.html")

@app.route("/about-us")
def about_us():
    return render_template("about_us.html")

@app.route("/menu")
def menu():
    if not "cart" in session:
        session["cart"] = {}
    db = sqlite3.connect("food.db")
    cursor = db.cursor()

    query = """SELECT category FROM category"""
    category_list = cursor.execute(query).fetchall()

    query = """SELECT * FROM menu"""
    menu = cursor.execute(query).fetchall()

    return render_template("menu.html", categories=category_list, menu=menu)

@app.route("/add-food", methods=["POST"])
def add_food():
    data = request.get_json()

    cart = session.get("cart")
    if not data["food-id"] in cart:
        cart[data["food-id"]] = 1
    else:
        cart[data["food-id"]] += 1
    session["cart"] = cart
    # print(session["cart"])
    return "added successfully!"

@app.route("/cart")
def cart():
    cart = session.get("cart")
    db = sqlite3.connect("food.db")
    cursor = db.cursor()

    dishes = []
    for id in cart:
        # Filter all dishes having the same id with the dishes in the cart
        query = """SELECT id, name, price, image FROM menu where id = ?"""
        dish = cursor.execute(query, (id, )).fetchone()
        dish = list(dish)
        dish.append(cart[id]) # add the amount of this dish
        dishes.append(dish)
    
    print(dishes)
    return render_template("cart.html", dishes=dishes)

@app.route("/checkout")
def finalize():
    cart = session.get("cart")
    db = sqlite3.connect("food.db")
    cursor = db.cursor()

    dishes = []
    for id in cart:
        # Filter all dishes having the same id with the dishes in the cart
        query = """SELECT id, name, price, image FROM menu where id = ?"""
        dish = cursor.execute(query, (id, )).fetchone()
        dish = list(dish)
        dish.append(cart[id]) # add the amount of this dish
        dishes.append(dish)

    print(dishes)

    return render_template("checkout.html", dishes=dishes)

if __name__ == "__main__":
    app.run(host = "0.0.0.0", debug = True)