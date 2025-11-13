from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me"

    @app.context_processor
    def inject_defaults():
        return {"current_year": datetime.now().year}

    @app.route("/")
    def home():
        return render_template("home.html")

    @app.route("/about")
    def about():
        return render_template("about.html")

    @app.route("/experience")
    def experience():
        return render_template("experience.html")

    @app.route("/skills")
    def skills():
        return render_template("skills.html")

    @app.route("/contact", methods=["GET", "POST"])
    def contact():
        if request.method == "POST":
            flash("Дякую за повідомлення! Скоро з вами зв'яжусь.")
            return redirect(url_for("contact"))
        return render_template("contact.html")

    return app


if __name__ == "__main__":
    create_app().run(debug=True)

