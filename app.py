from flask import Flask, request,jsonify,render_template
from openai import OpenAI
import os
app = Flask(__name__)


client = ''
chat_history = []
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    global chat_history
    data = request.get_json()
    user_message = data.get("message")

    chat_history.append({"role": "user", "content" : user_message})

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages = [
                {"role": "system",
                 "content": (
                     "You are a helpful multiligual customer support assistant."
                     "You can respond in Tagalog, English, or any language the user uses."
                     "Detect the language and reply naturally in the same language."
                 )
                }
            ] + chat_history
        )

        bot_message = response['choices'][0]['message']['content']
        chat_history.append({"role":"assistant", "content": bot_message})

    except Exception as e:
        bot_message = "Pasensya na par, nagerror eh!"
        print(e)

    return jsonify({"response": bot_message})

if __name__ == "__main__":
    app.run(debug=True)

    

