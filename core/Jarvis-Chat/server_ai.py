from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)
client = OpenAI()

@app.route("/ask", methods=["POST"])
def ask_ai():
    user_message = request.json.get("message")

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": user_message}
        ]
    )

    answer = response.choices[0].message.content
    return jsonify({"response": answer})

app.run(host="0.0.0.0", port=5000)
