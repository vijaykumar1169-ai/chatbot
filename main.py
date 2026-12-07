import os
from flask import Flask, request, jsonify
from google import genai

app = Flask(__name__)

# यह Render के Environment Variable से आपकी API Key लेगा
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

@app.route("/", methods=["GET"])
def home():
    return "आपका Chatbot सफलतापूर्वक चल रहा है!"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    
    if not user_message:
        return jsonify({"error": "कृपया कोई संदेश भेजें"}), 400
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_message,
    )
    return jsonify({"reply": response.text})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)