from flask import render_template,redirect,request


def login():
    if request.method =="GET":
        return render_template("login.html")
    else:
      uname = request.form["uname"]
      pwd = request.form["pwd"]
      if uname == "Firstbit" and pwd =="admin@123":
        #redirect -> to send the user to diff url
        return redirect("/welcome")
      else:
         return redirect("/login")


def welcome():
   return "welcome user"      