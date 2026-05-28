from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("spam_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    comment = request.form["comment"]

    # Convert text
    comment_vector = vectorizer.transform([comment])

    # Predict
    prediction = model.predict(comment_vector)[0]

    return render_template(
        "index.html",
        prediction=prediction,
        comment=comment
    )


if __name__ == "__main__":
    app.run(debug=True)