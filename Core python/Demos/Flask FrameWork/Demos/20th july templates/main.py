from flask import Flask , render_template , request

#create a Flask application object
app = Flask(__name__)


@app.route("/displayName")
def displayName():
    name = "Kapil Hande"
    return render_template("displayName.html",uname=name)


@app.route("/displayNames")
def displayNames():
    firstname = "Komal"
    secondname = "gauri"
    return render_template("displayNames.html",firstname=firstname,secondname=secondname)

@app.route("/displayList")
def displayList():
    data = ['Om','Ved','Ishwar','Komal','Gauri']
    return render_template("displayList.html",data = data)

@app.route("/displayNestedList")
def displayNetsedList():
    data = [[101,'Om',78],[101,'Ved',76],[103,'Ishwar',88],[104,'Komal',91],[105,'Gauri',88]]
    return render_template("displayNestedList.html",data = data)

@app.route("/displayDict")
def displayDict():
    data = {101:["om",78],102:["Ved",76],103:["Ishwar",88],
            104:["Koma",91],105:["Gauri",88]}
    return render_template("displayDict.html",data=data)

# @app.route("/sum",methods=['GET','POST'])
# def getSum():
#     if request.method=='GET':
#         return render_template("addNumbers.html",result="Sum"+str(result))   
#     else:
#        num1 = int(request.form['num1'])
#        num2 = int(request.form['num2'])
#        result = "Sum =" + str(result)
     
#URL route for the login page
@app.route('/signin',methods=['GET',"POST"])
def login():
    if request.method == 'GET':
      return render_template("login.html")
    else:
        uname = request.form['uname']
        pwd = request.form['pwd']
        if uname == 'Firstbit' and pwd == 'flask123':
            return "login successful"
        else:
            return "login Failed"
    
if __name__ == '__main__':
    app.run(debug=True) #start the server 

