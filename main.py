from flask import Flask 

app = Flask(__name__)
@app.route("/")
def home():
    return "hello world"
@app.route("/abc")
def abc():
    return "This is abc page"
@app.route("/<name>")
def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    app.run(debug=True)