from flask import flask

app = Flask(__name__)

@app,route("/")
def home():
  return "Hello from Paas"

if __name__ == "__main__"
  app.run()
