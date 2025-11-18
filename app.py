from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "34JzCPGSLvOLgxuPqg23uRaL0fAXB8EOF5dFtjwP"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        query = request.form.get("query")

        url = f"https://api.nal.usda.gov/fdc/v1/foods/search?api_key={API_KEY}"
        params = {"query": query, "pageSize": 10}

        response = requests.post(url, json=params)
        data = response.json()

        foods = data.get("foods", [])

        return render_template("resultados.html", foods=foods)

    return render_template("index.html")


@app.route("/food/<int:fdc_id>")
def food_detail(fdc_id):

        url = f"https://api.nal.usda.gov/fdc/v1/food/{fdc_id}?api_key={API_KEY}"

        response = requests.get(url)
        food = response.json()

        return render_template("detalle.html", food=food)


if __name__ == "__main__":
    app.run(debug=True)
