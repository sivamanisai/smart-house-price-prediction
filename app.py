from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load("model.pkl")


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    # Get input values
    area = int(request.form['Area'])
    bedrooms = int(request.form['Bedrooms'])
    bathrooms = int(request.form['Bathrooms'])
    floors = int(request.form['Floors'])
    year = int(request.form['YearBuilt'])

    location = request.form['Location']
    condition = request.form['Condition']
    garage = request.form['Garage']

    # Create DataFrame
    data = pd.DataFrame({
        "Area": [area],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Floors": [floors],
        "YearBuilt": [year],

        "Location_Rural": [1 if location == "Rural" else 0],
        "Location_Suburban": [1 if location == "Suburban" else 0],
        "Location_Urban": [1 if location == "Urban" else 0],

        "Condition_Fair": [1 if condition == "Fair" else 0],
        "Condition_Good": [1 if condition == "Good" else 0],
        "Condition_Poor": [1 if condition == "Poor" else 0],

        "Garage_Yes": [1 if garage == "Yes" else 0]
    })

    # Predict
    prediction = model.predict(data)[0]

    # Return result
    return render_template(
        "index.html",
        prediction=round(prediction, 2),
        form=request.form
    )


if __name__ == "__main__":
    app.run(debug=True)