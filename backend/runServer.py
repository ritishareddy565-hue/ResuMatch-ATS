from flask import Flask

app = Flask("myapp")

@app.route("/")
def home():
return "Backend Running"

print("Server file loaded")

