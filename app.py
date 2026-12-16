

from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>It works!</p>"

@app.route("/about")
def about():
    return "<h1>About Us</h1><p>Welcome to College FAQ Helper!</p>"

if __name__ == "__main__":
    app.run(debug=True)
