from flask import Flask, request, jsonify
from mailsender import sendMail
app = Flask(__name__)


@app.route('/')
def index():
    jsonData = request.json

    sendMail(jsonData['email'], jsonData['password'],
             jsonData['subject'], jsonData['body'], jsonData['reciever'])
    return 'done'


if __name__ == "__main__":
    app.run(debug=True)
