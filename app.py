from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session
from translations import get_translation, TRANSLATIONS


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me"

    def get_language():
        """Get current language from session or default to Ukrainian."""
        return session.get('language', 'uk')

    @app.context_processor
    def inject_defaults():
        lang = get_language()
        return {
            "current_year": datetime.now().year,
            "lang": lang,
            "t": lambda key: get_translation(lang, key),
            "other_lang": "en" if lang == "uk" else "uk"
        }

    @app.route("/set_language/<lang>")
    def set_language(lang):
        """Set language preference."""
        if lang in ['uk', 'en']:
            session['language'] = lang
        return redirect(request.referrer or url_for('home'))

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
        lang = get_language()
        if request.method == "POST":
            flash(get_translation(lang, "contact_success"))
            return redirect(url_for("contact"))
        return render_template("contact.html")

    return app


if __name__ == "__main__":
    create_app().run(debug=True)

