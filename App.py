from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        a = int(request.form["a"])
        b = int(request.form["b"])
        result = a + b

        return render_template("result2.html", result=result)

    return render_template("index2.html")

if __name__ == "__main__":
    app.run(debug=True)
