from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "status": "online",
        "projeto": "AutoMail AI Solution",
        "mensagem": "O motor está ligado! 🚀"
    })

if __name__ == '__main__':
    app.run(debug=True)