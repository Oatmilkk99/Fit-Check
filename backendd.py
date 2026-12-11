from flask import Flask, jsonify, redirect, request
from flask import render_template
from sqlalchemy.orm.base import _inspect_mapped_class
from database import User, feeddeback
from database import session
from uuid import uuid4
from sendmail import sendverficatttionnnemail
from flask import session as flasksession


app = Flask(__name__)
app.secret_key = "mlybtjwif"

@app.route("/login",methods=["POST","GET"])
def login():
	if request.method == "POST":
		Email = request.form["email"]
		Password = request.form["password"]

		#read databaseee and check if it exists

		fetched_user = session.query(User).filter(User.email==Email, User.password==Password).first()
    
		if fetched_user == None:
			print("userrrr si exist")
		else:
			#store user info in browser
			flasksession["email"]=Email
			print("userrrrrr founddd no 404")
			return redirect("/workout")


	return render_template("incase.html")

@app.route("/signup",methods=["POST","GET"])

def signup():
	if request.method == "POST":
		Name = request.form["Name"]
		Email = request.form["email"]
		Password = request.form["password"]
		print(Name)
		print(Email)
		print(Password)
		#savetodatabase

		newuser = User(name=Name,email=Email,password=Password,mystery_text=str(uuid4()))
		session.add(newuser)
		session.commit()
		#TO DO:send confirmation
		sendverficatttionnnemail("http://127.0.0.1:5000?q="+newuser.mystery_text,toomail=newuser.email)
		return("this verification email has been sent, hushhhh")



	return render_template("signup.html")
@app.route("/workout")
def workout():
	if flasksession.get("email") == None:
		return redirect("/login")
	else:
		return render_template("incasep2.html",email=flasksession["email"])

@app.route("/")
def verify():
	#read mysterrryy texttt
	mysteryyttext = request.args.get("q")
	#checcck if in database
	matchingguserr = session.query(User).filter(User.mystery_text==mysteryyttext).first()
	#if in database verify user
	if matchingguserr == None:
		return "this mysteryyttext is invalidd, hushhhh"
	else:
		matchingguserr.confirmed = True
		session.commit()
		return "verifiedddd"
	return render_template("incasep2.html")

@app.route("/feedback",methods=["POST","GET"])
def feedd():
	if request.method == "POST":
		print(request.get_json())
		Message = request.get_json()["message"]

		newfeeddeback = feeddeback(message=Message)
		session.add(newfeeddeback)
		session.commit()
	return jsonify({"SUCCESS!!":True})

@app.route("/logout")
def loggout():
	#delete session
	flasksession.clear()
	return redirect("/login")
		
app.run()

