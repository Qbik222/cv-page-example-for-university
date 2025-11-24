import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, session
from translations import get_translation, TRANSLATIONS


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "change-me-in-production")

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
            # Server-side validation
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            topic = request.form.get("topic", "")
            message = request.form.get("message", "").strip()
            
            errors = []
            
            # Validate name
            if not name:
                errors.append(get_translation(lang, "validation_name_required"))
            elif len(name) < 2:
                errors.append(get_translation(lang, "validation_name_min"))
            elif len(name) > 100:
                errors.append(get_translation(lang, "validation_name_max"))
            
            # Validate email
            if not email:
                errors.append(get_translation(lang, "validation_email_required"))
            elif "@" not in email or "." not in email.split("@")[-1]:
                errors.append(get_translation(lang, "validation_email_invalid"))
            elif len(email) > 255:
                errors.append(get_translation(lang, "validation_email_max"))
            
            # Validate message
            if not message:
                errors.append(get_translation(lang, "validation_message_required"))
            elif len(message) < 10:
                errors.append(get_translation(lang, "validation_message_min"))
            elif len(message) > 2000:
                errors.append(get_translation(lang, "validation_message_max"))
            
            # If there are errors, show them
            if errors:
                for error in errors:
                    flash(error, "error")
            else:
                # All validation passed
                flash(get_translation(lang, "contact_success"), "success")
                return redirect(url_for("contact"))
        
        return render_template("contact.html")

    return app


# Для Render/Gunicorn
app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

