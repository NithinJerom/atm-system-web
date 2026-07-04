from flask import Flask, render_template, request

app = Flask(__name__)

PIN = "1234"
balance = 10000
history = []


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["POST"])
def login():

    pin = request.form["pin"]

    if pin == PIN:
        return render_template("dashboard.html")
    else:
        return "<h2>❌ Invalid PIN! Go back and try again.</h2>"


@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


@app.route("/balance")
def show_balance():
    global balance
    return render_template("balance.html", balance=balance)


@app.route("/deposit", methods=["GET", "POST"])
def deposit():

    global balance

    if request.method == "POST":

        amount = float(request.form["amount"])

        if amount > 0:
            balance += amount
            history.append(f"Deposited ₹{amount}")

        return render_template("balance.html", balance=balance)

    return render_template("deposit.html")


@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():

    global balance

    if request.method == "POST":

        amount = float(request.form["amount"])

        if amount <= 0:
            return "<h2>❌ Enter a valid amount!</h2>"

        elif amount > balance:
            return "<h2>❌ Insufficient Balance!</h2>"

        else:
            balance -= amount
            history.append(f"Withdrew ₹{amount}")

            return render_template("balance.html", balance=balance)

    return render_template("withdraw.html")


@app.route("/change_pin", methods=["GET", "POST"])
def change_pin():

    global PIN

    if request.method == "POST":

        old_pin = request.form["old_pin"]
        new_pin = request.form["new_pin"]

        if old_pin == PIN:

            PIN = new_pin

            return """
            <h2>✅ PIN Changed Successfully!</h2>

            <a href="/dashboard">
                <button>Back to Dashboard</button>
            </a>
            """

        else:

            return """
            <h2>❌ Incorrect Current PIN!</h2>

            <a href="/change_pin">
                <button>Try Again</button>
            </a>
            """

    return render_template("change_pin.html")


@app.route("/history")
def show_history():
    return render_template("history.html", history=history)


if __name__ == "__main__":
    app.run(debug=True)