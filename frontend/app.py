from flask import Flask, render_template, request
import requests

app = Flask(__name__)

FASTAPI_URL = "http://127.0.0.1:8000/chat"


@app.route("/", methods=["GET", "POST"])
def home():

    answer = None
    question = None

    if request.method == "POST":

        question = request.form["question"]

        response = requests.post(
            FASTAPI_URL,
            json={"question": question}
        )

        data = response.json()

        answer = data["answer"]

    return render_template(
        "index.html",
        answer=answer,
        question=question
    )


if __name__ == "__main__":
    app.run(debug=True)