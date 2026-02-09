from flask import Flask, render_template, request, session
import random

app = Flask(__name__)
app.secret_key = "secret_key_for_session"

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    message_type = ""

    if request.method == "POST":
        action = request.form.get("action")

        if action == "generate":
            otp = random.randint(100000, 999999)
            session["otp"] = str(otp)
            message = f"Your OTP is {otp}"
            message_type = "info"

        elif action == "verify":
            user_otp = request.form.get("otp")

            if "otp" in session:
                if user_otp == session["otp"]:
                    message = "OTP Verified Successfully 🎉"
                    message_type = "success"
                    session.pop("otp")
                else:
                    message = "Invalid OTP ❌"
                    message_type = "error"
            else:
                message = "Please generate OTP first"
                message_type = "error"

    return render_template("index.html", message=message, message_type=message_type)

if __name__ == "__main__":
    app.run(debug=True)
