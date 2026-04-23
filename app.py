from flask import Flask , render_template , request

app= Flask (__name__)

#Home route(show login page)
@app.route("/")
def home():
    return render_template("index.html")

#Handle from submission
@app.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form["password"]

    print("Email:", email)
    print("Password:", password)

    return "Login data received!"

if __name__ == "__main__":
    app.run(debug=True)
    
