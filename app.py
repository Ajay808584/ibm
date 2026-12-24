
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)


# ---------------- DATABASE CONNECTION ----------------

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="Ajay@9050",
        database="factoryiq"
    )


# ---------------- HOME DASHBOARD ----------------

@app.route("/")
def home():

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM projects")
    projects = cursor.fetchall()

    cursor.execute("SELECT * FROM production")
    production = cursor.fetchall()

    cursor.execute("SELECT * FROM quality")
    quality = cursor.fetchall()

    cursor.execute("SELECT * FROM inventory")
    inventory = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template(
        "index.html",
        projects=projects,
        production=production,
        quality=quality,
        inventory=inventory
    )


# ---------------- ADD PROJECT ----------------

@app.route("/add_project", methods=["POST"])
def add_project():

    project_name = request.form["project_name"]
    customer = request.form["customer"]
    progress = request.form["progress"]
    status = request.form["status"]

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        """INSERT INTO projects
        (project_name, customer, progress, status)
        VALUES (%s, %s, %s, %s)""",
        (project_name, customer, progress, status)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for("home"))


# ---------------- ADD PRODUCTION ----------------

@app.route("/add_production", methods=["POST"])
def add_production():

    product = request.form["product"]
    planned = request.form["planned"]
    actual = request.form["actual"]
    defective = request.form["defective"]

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        """INSERT INTO production
        (product, planned, actual, defective)
        VALUES (%s, %s, %s, %s)""",
        (product, planned, actual, defective)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for("home"))


# ---------------- ADD QUALITY RECORD ----------------

@app.route("/add_quality", methods=["POST"])
def add_quality():

    product = request.form["product"]
    total_tested = request.form["total_tested"]
    defective = request.form["defective"]
    issue = request.form["issue"]

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        """INSERT INTO quality
        (product, total_tested, defective, issue)
        VALUES (%s, %s, %s, %s)""",
        (product, total_tested, defective, issue)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for("home"))


# ---------------- ADD INVENTORY ----------------

@app.route("/add_inventory", methods=["POST"])
def add_inventory():

    item_name = request.form["item_name"]
    stock = request.form["stock"]
    minimum_stock = request.form["minimum_stock"]

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        """INSERT INTO inventory
        (item_name, stock, minimum_stock)
        VALUES (%s, %s, %s)""",
        (item_name, stock, minimum_stock)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for("home"))


# ---------------- UPDATE INVENTORY STOCK ----------------

@app.route("/update_inventory/<int:item_id>", methods=["POST"])
def update_inventory(item_id):

    stock = request.form["stock"]

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "UPDATE inventory SET stock = %s WHERE id = %s",
        (stock, item_id)
    )

    db.commit()
    cursor.close()
    db.close()

    return redirect(url_for("home"))


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    app.run(debug=True)
