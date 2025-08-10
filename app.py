from flask import Flask, render_template, request
from flask import redirect, flash, url_for
from flask import session
from markupsafe import escape
from weather import get_lat_lon, get_temprature
from database import query_db, init_db

app = Flask(__name__)
app.secret_key = "alskjfopiyweryorjoshfihaslfhuiowehriewhriowehuirowieureyriewlkdh"

import click
from flask.cli import with_appcontext

@click.command('init-db')
@with_appcontext
def init_db_command():
    """Clear the existing data and create new tables."""
    init_db()
    click.echo('Initialized the database.')

app.cli.add_command(init_db_command)

@app.route("/")
def index():
    email = session.get("email", None)
    if email:
        user = query_db("SELECT * FROM user WHERE email=?", [email], one=True)
        cities = query_db("SELECT city FROM city WHERE email=?", [email])
        cities = [row[0] for row in cities]
        data = []
        for city in cities:
            lat, lon = get_lat_lon(city)
            if lat and lon:
                temp = get_temprature(lat, lon)
                if temp:
                    data.append(temp)
        return render_template("weather.html", username=user[3], city=data)
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    if not email or not password:
        flash("Error! Invalid Form Data! Please Try Again")
        return redirect(url_for('index'))

    user = query_db('SELECT * FROM user WHERE email=?', [email], one=True)

    if not user:
        flash("Error! No Such Account Exists!")
        flash("Please Signup or check your login details")
    elif user[2] == password:
        session['email'] = user[1]
        return redirect(url_for("index"))
    else:
        flash("Error! Invalid Password Try Again!")

    return redirect(url_for('index'))

@app.route("/signup")
def signup():
    return render_template("signup.html")

@app.route("/mk_signup", methods=["POST"])
def mk_signup():
    name = request.form.get("name", "").strip().title()
    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    if not all([name, email, password]):
        flash("Error! Invalid Form Data! Please Check")
        return redirect(url_for("signup"))

    user = query_db("SELECT * FROM user WHERE email=?", [email], one=True)
    if user:
        flash("Error! Account Already Exists! Please Sign In")
        return redirect(url_for("index"))

    query_db("INSERT INTO user(email, password, name) VALUES (?, ?, ?)", [email, password, name])
    flash("Account Successfully Created! Please Sign In")
    return redirect(url_for("index"))

@app.route("/logout")
def logout():
    session.pop("email", None)
    return redirect(url_for("index"))

@app.route("/add_city", methods=["POST"])
def add_city():
    email = session.get("email", None)
    if not email:
        flash("Error! Please Login First to Add City!")
        return redirect(url_for("index"))

    city = escape(request.form.get("city", "")).strip().lower()
    if not city:
        flash("Error! City name cannot be empty.")
        return redirect(url_for("index"))

    existing_city = query_db("SELECT * FROM city WHERE email=? AND city=?", [email, city], one=True)
    if existing_city:
        flash("Error! City Already Exists!")
    else:
        coords = get_lat_lon(city)
        if coords:
            query_db("INSERT INTO city VALUES (?, ?)", [email, city])
        else:
            flash("Error! Invalid City Name! City Not Found!")

    return redirect(url_for("index"))

@app.route("/delete/<name>")
def delete(name):
    email = session.get("email")
    if email:
        city_name = name.strip().lower()
        query_db("DELETE FROM city WHERE email=? AND city=?", [email, city_name])
    else:
        flash("!Need to Login First To Delete a City!")

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
