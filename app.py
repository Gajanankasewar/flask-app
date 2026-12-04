from flask import *
app=Flask(__name__)

@app.route("/")
def home():
    render_template("home.html")

@app.route("/about")
def about():
    return "About Flask"

@app.route("/reg")
def reg():
   return render_template("reg.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/gallary")
def gallary():
    return "This is collection page"

if __name__=="__main__":
    app.run(debug=True)


