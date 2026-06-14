from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    bmi = None
    status = ""
    if request.method == "POST":
        weight = float(request.form.get("weight"))
        height = float(request.form.get("height"))
        bmi = round(weight / (height * height), 1)

        if bmi < 18.5:
            status = "Underweight"
        elif 18.5 <= bmi < 25:
            status = "Normal weight"
        elif 25 <= bmi < 30:
            status = "Overweight"
        else:
            status = "Obesity"

    return render_template("index.html", bmi=bmi, status=status)

if __name__ == "__main__":
    app.run(debug=True)