from flask import Flask , render_template , request

#create a Flask application object
app = Flask(__name__)


@app.route("/sum",methods=['GET','POST'])
def getSum():
    if request.method=='GET':
        return render_template("addNumbers.html")   
    else:
       num1 = int(request.form['num1'])
       num2 = int(request.form['num2'])
       result = num1 + num2 
       return render_template("addNumbers.html",result="Sum "+str(result))

if __name__ == '__main__':
    app.run(debug=True) #start the server        

    