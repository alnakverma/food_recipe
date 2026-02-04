from flask import Flask, request, jsonify
from intent import classify_intent
from recipe import fetch_recipe

app = Flask(__name__)


@app.route("/")
def home():
    return "Recipe Chatbot Backend Running"


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    query = data.get("query")

    intent = classify_intent(query)
    print("Predicted Intent:", intent)

    if intent == "RECIPE":
        answer = fetch_recipe(query)
    else:
        answer = "Please provide food ingredients to get a recipe."

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)
