from flask import request
from models.user import User
from flask import jsonify, redirect, render_template

class UserController:
    
    def __init__(self, userRepository):
        self.userRepository = userRepository
    
    def login(self):
        email = request.form.get("email")
        passw = request.form.get("passw")

        user = User(name="", email=email, birthday="", passw=passw)
        
        userresp = self.userRepository.login(user)
        
        if userresp != None:
            return redirect("/home")
        else:
            return render_template("index.html",
                params={"msg": "ERROR EN LAS CREDENCIALES", 
                        "styles": "style=display:block;"})
        
    def home(self):
        return render_template("home.html")