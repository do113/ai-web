from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def abuton():
    message = ''
    if request.method == "POST":
        message = 'AI HỎI'
    return f'''
    <body style="background-color:pink;text-align:center;">
    <h1 style = 'color:red;'>???</h1>
    <form method = 'POST'>
        <button type="submit" style = 'background-color:yellow;'> nút bấm </button>
    </form>
    <h1 style = 'color:red;'>{message}</h1>
    <h2 style = 'color:blue;'>website : Đô béo 🤣🤣🤣🤣🤣🤣 </h2>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))