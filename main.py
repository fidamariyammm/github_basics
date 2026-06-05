from flask import Flask,render_template

app = Flask(__name__)
@app.route("/")
def home():
    return render_template ("hello world")
@app.route("/abc")
def abc():
    return render_template ("This is abc page")
@app.route("/<name>")
def greet(name):
    return render_template( f"Hello, {name}!")

if __name__ == "__main__":
    app.run(debug=True)