from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nama = request.form.get("nama")
        return redirect(url_for("success", nama=nama))
    return render_template("index.html")

@app.route("/success/<nama>")
def success(nama):
    return render_template("success.html", nama=nama)

if __name__ == "__main__":
    app.run(debug=True)
