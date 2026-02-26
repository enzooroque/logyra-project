from flask import Flask, render_template
from app import app
from forms import RegisterForm

app = Flask(__name__)

# routes


@app.route("/")
def homepage():
    return render_template("homepage.html")


@app.errorhandler(404)
def page_not_found(e):
    return render_template("error404.html"), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template("error500.html"), 500