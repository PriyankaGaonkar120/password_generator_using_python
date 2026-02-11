from flask import Flask, render_template, request
import secrets
import string
import re

app = Flask(__name__)

# ------------------------
# PASSWORD GENERATOR
# ------------------------
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

# ------------------------
# PASSWORD STRENGTH CHECKER
# ------------------------
def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

# ------------------------
# ROUTES
# ------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    generated_password = None
    strength = None

    if request.method == "POST":
        if "generate" in request.form:
            length = int(request.form.get("length"))
            generated_password = generate_password(length)
            strength = check_strength(generated_password)

        elif "check" in request.form:
            password = request.form.get("password")
            strength = check_strength(password)

    return render_template("index.html",
                           generated_password=generated_password,
                           strength=strength)

if __name__ == "__main__":
    app.run(debug=True)
