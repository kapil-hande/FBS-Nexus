from flask import Flask , render_template

#create a Flask application object
app = Flask(__name__)

#URL route for the home page
@app.route('/home')
def home():
    return "This is the home page"

#URL route for the login page
@app.route('/signin')
def login():
    return render_template("login.html")

@app.route('/verify')
def verify():
    return "I am a verify method, I will verify login credential"

#URL route for the signup page
@app.route('/signup')
def register():
    print("I am register")
    return "This is the signup page"

if __name__ == '__main__':
    app.run() #start the server 


