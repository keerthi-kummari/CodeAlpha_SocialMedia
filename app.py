from flask import Flask, render_template, request

app = Flask(__name__)
posts = []

@app.route("/", methods=["GET","POST"])
def home():
    if request.method=="POST":
        posts.append(request.form["post"])
    return str(posts)

app.run(debug=True)