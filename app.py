from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Your API server running on Azure
api_url = "https://salary-prediction-api-beejhme8gce4euc2.centralus-01.azurewebsites.net/predict"


@app.route("/")
def home():
    return render_template("index.html", prediction=None, error=None)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        input_data = {
            "age": int(request.form["age"]),
            "gender": int(request.form["gender"]),
            "country": int(request.form["country"]),
            "highest_deg": int(request.form["highest_deg"]),
            "coding_exp": int(request.form["coding_exp"]),
            "title": int(request.form["title"]),
            "company_size": int(request.form["company_size"])
        }

        response = requests.post(api_url, json=input_data)
        response.raise_for_status()

        result = response.json()
        predicted_salary = result.get("predicted_salary")

        if predicted_salary is None:
            return render_template(
                "index.html",
                prediction=None,
                error="The API did not return a salary prediction."
            )

        formatted_salary = f"${predicted_salary:,.2f}"

        return render_template(
            "index.html",
            prediction=formatted_salary,
            error=None
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction=None,
            error=f"Something went wrong: {e}"
        )


if __name__ == "__main__":
    app.run(debug=True, port=5001)