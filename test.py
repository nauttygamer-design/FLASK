# import flask 
from flask import * 

# initialize the app
app = Flask(__name__)

# define your route/endpoint 
@app.route("/api/home")
# define function 
def home() :
    return jsonify({ "message" : "welcome home"})
# products
@app.route("/api/products")
def products() :
    return jsonify({"message":"welcome to our products"})
# services
@app.route("/api/services")
def services():
    return jsonify({"message":"welcome to our services"})
# contact
@app.route("/api/contact")
def contact():
    return jsonify({"message":"Contact us on all platform"})

# shopping
@app.route("/api/shopping")
def shopping() :
    return jsonify({"message":"Shop at an affordable price in our shops"})

#groceries
@app.route("/api/groceries")
def groceries():
    return jsonify({"message":"we have all groceries"})
# addition 
@app.route("/api/addition",methods = ["POST"])
def addition () :
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer = int(num1) + int(num2)
    return jsonify ({"sum":answer})
# subtraction 
@app.route("/api/subtraction",methods = ["POST"])
def subtraction () :
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer = int(num1) - int(num2)
    return jsonify ({"difference":answer})
# division 
@app.route("/api/division",methods = ["POST"])
def division () :
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer = int(num1) / int(num2)
    return jsonify ({"division":answer})
# multiplication 
@app.route("/api/multiplication",methods = ["POST"])
def multiplication () :
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer = int(num1) * int(num2)
    return jsonify ({"product":answer})
# simple interest 
@app.route("/api/simple_interest",methods=["POST"])
def simple_interest () :
    p = request.form["p"]
    r = request.form["r"]
    t = request.form["t"]
    answer = int(p)*float(r)*int(t)
    return jsonify ({"simple_interest":answer})

# run the application 
app.run(debug = True)
