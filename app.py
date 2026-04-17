from flask import Flask, request

app = Flask(__name__)

emoji_dict = {
    "happy": "😊",
    "sad": "😢",
    "love": "❤️",
    "cool": "😎"
}

def convert_text(text):
    words = text.split()
    return " ".join([emoji_dict.get(w.lower(), w) for w in words])

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        text = request.form["text"]
        result = convert_text(text)

    return f"""
    <h1>😊 Emoji Converter</h1>
    <form method="POST">
        <input name="text" placeholder="Enter text">
        <button type="submit">Convert</button>
    </form>
    <h2>{result}</h2>
    """

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)