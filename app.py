from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def login():
    pesan = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "123":
            pesan = "Login berhasil"
        else:
            pesan = "Login gagal"

    return render_template("login.html", pesan=pesan)

if __name__ == "__main__":
    app.run(debug=True)
