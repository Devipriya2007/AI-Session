from flask import Flask,request
app=Flask(__name__)
@app.route("/")
def home():
    return """
    <form action="/submit" method="POST">
        <input type="text" name="username" placeholder="Enter your name">
        <button type="submit">Submit</button>
    </form>
    """

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("username")
    return f"Hello {name}, welcome!"

if __name__=="__main__":
    app.run(debug=True)
