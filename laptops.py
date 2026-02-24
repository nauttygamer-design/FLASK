# import flask 
from flask import *

import pymysql
import os

# initialize the app
app = Flask(__name__)
app.config["UPLOAD_FOLDER"]= "static/images"
# define your route/endpoint
@app.route("/api/signup", methods = ["POST"])
# define your function to signup 
def signup () :
   # get users inputs from the form 
   username = request.form["username"]
   email = request.form["email"]
   password = request.form["password"]
   phone = request.form["phone"]

   # establish connections to the database 
   connection = pymysql.connect(host="localhost" , user="root" , password="" , database="mbunisokogarden")
   # define your cursor 
   cursor = connection.cursor()
   # define the sql to insert 
   sql = "insert into users (username,email,password,phone) values (%s,%s,%s,%s)"

   # define your data 
   # nb ;comes from step 3
   data = (username,email,password,phone)

   # execute/run query 
   cursor.execute(sql,data)
   # commit/save changes 
   connection.commit()
   # give response to the user 
   return jsonify({"message":"Signup successful"})
# signin/login 
# define your route/endpoint
@app.route("/api/signin", methods=["POST"])

# define your functions 
def signin () :
   # get user inputs from the form 
   email = request.form["email"]
   password = request.form["password"]

   # establish connections to the database 
   connection = pymysql.connect(host="localhost", user="root", password="", database="mbunisokogarden")

   # define your cursor 
   cursor = connection.cursor(pymysql.cursors.DictCursor)

   # define sql to select 
   sql ="select * from users where email =%s and password = %s"

   # define your data 
   data = (email , password)

   # execute/run query 
   cursor.execute (sql,data)

   # check if user exists 
   if cursor.rowcount == 0 :
      return jsonify ({"message":"login failed"})
   else :
      user = cursor.fetchone()
      return jsonify ({"message":"login success", "user" : user})
   
  
# add laptops 
# define your route/endpoint 
@app.route("/api/addlaptops",methods=["POST"])

# define your functions 
def addlaptops () :

   # get user inputs from the form 
   name=request.form["name"]
   brand=request.form["brand"]
   processor=request.form["processor"]
   ram=request.form["ram"]
   storage=request.form["storage"]
   screensize=request.form["screensize"]
   price=request.form["price"]
   stock=request.form["stock"]
   photo=request.files["photo"]
   
   # define the file name 
   filename = photo.filename

   # define where image will be saved 
   photopath = os.path.join(app.config["UPLOAD_FOLDER"] , filename)

   # save image
   photo.save(photopath)


   # establish database connections 
   connection = pymysql.connect(host="localhost",user="root",password="", database="mbunisokogarden")


   # define your cursor 
   cursor = connection.cursor()

   #  define sql to insert 
   sql = "insert into laptops(name,brand,processor,ram,storage,screensize,price,stock,photo) values(%s,%s,%s,%s,%s,%s,%s,%s,%s)"

   # define your data 
   data = (name,brand,processor,ram,storage,screensize,price,stock,filename)

   # execute/run query
   cursor.execute(sql,data)

   # commit/save changes 
   connection.commit()

   # give response to the user 
   return jsonify({"message":"Laptops added successfully"})

# fetch/get products 
# define your route 
@app.route("/api/getlaptops")
# define your functions 
def getlaptops () :
   # connection to db 
   connection = pymysql.connect(host="localhost",user="root",password="",database="mbunisokogarden")

   # define your cursor 
   cursor = connection.cursor (pymysql.cursors.DictCursor)

   # sql to select 
   sql = "select * from laptops"

   # execute/run query 
   cursor.execute (sql)

   # fetch all products 
   alllaptops = cursor.fetchall()

   # return all the products 
   return jsonify (alllaptops)















# run application 
app.run(debug=True)