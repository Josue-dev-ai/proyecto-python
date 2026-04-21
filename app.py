from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/calcular", methods=["POST"])
def calcular():
    num1 = float(request.form["num1"])
    num2 = float(request.form["num2"])
    op = request.form["operacion"]

    if op == "1":
        resultado = num1 + num2
    elif op == "2":
        resultado = num1 - num2
    elif op == "3":
        resultado = num1 * num2
    elif op == "4":
        resultado = num1 / num2 if num2 != 0 else "Error: división por 0"

    return render_template("resultado.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)