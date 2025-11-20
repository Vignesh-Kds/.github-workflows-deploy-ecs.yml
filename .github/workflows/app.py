from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello from inside a Docker container! 🚀"

if __name__ == "__main__":
    # Important: listen on 0.0.0.0 so Docker can expose it
    app.run(host="0.0.0.0", port=5000)
