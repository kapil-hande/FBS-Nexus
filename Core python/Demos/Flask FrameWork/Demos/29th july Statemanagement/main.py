from flask import Flask, render_template, request,redirect 

app = Flask(__name__)

@app.route("/hiddenDemo",methods=['GET',"POST"])
def hiddenDemo():
    if request.method == "GET":
        return render_template("hiddenDemo.html")
    else:
        fname = request.form['fname']
        lname = request.form['lname']
        uname = fname+" " +lname
        return render_template("hiddenDemo.html",uname = uname)

@app.route("/addToCard",methods=['GET','POST'])
def addToCart():
    if request.method =="GET":
        data = ""
        return render_template("addToCart.html",data = data)
    else:
       pname = request.form["pname"]
       data = request.form["data"]

       if data == "":
           data = pname

       elif pname not in data:
           data+= ","+pname
       return render_template("addToCart.html",data = data)


@app.route("/queryDemo",methods=['GET','POST'])
def queryDemo():
    if request.method =="GET":
        return render_template("queryString.html")
    else:
        fname = request.form['fname']
        lname = request.form['lname']
        url = "demoQuery?fname="+fname+"&lname="+lname
        return redirect(url)

@app.route("/demoQuery")
def demoQuery():
    fname = request.args["fname"]
    lname = request.args["lname"]
    uname = fname +" "+lname 
    return "Hello "+uname 


if __name__ =="__main__":
    app.run(debug=True,port=7000)

