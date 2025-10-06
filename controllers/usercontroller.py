from flask import request
from models.user import User
from flask import jsonify, redirect, render_template, make_response
from security.checklogin import require_login
import json
import base64

class UserController:
    
    def __init__(self, userRepository):
        self.userRepository = userRepository
        
       
    
    def login(self):
        email = request.form.get("email")
        passw = request.form.get("passw")

        user = User(name="", email=email, birthday="", passw=passw)
        
        userresp = self.userRepository.login(user)
        
        def set_default(obj):
            if isinstance(obj, set):
                return list(obj)
            raise TypeError 
        
        if userresp != None:
            resp = make_response(redirect("/home"))
            # session['logged_in'] = True
            data = {"id": userresp[0], "name": userresp[1]}
            dumps = json.dumps(data)
            # encoded = base64.b64encode(dumps.encode()).decode()
            resp.set_cookie("login_cookie", dumps, httponly=False, max_age=60)
            return resp
        else:
            return render_template("index.html",
                params={"msg": "ERROR EN LAS CREDENCIALES", 
                        "styles": "style=display:block;"})
        
    @require_login
    def home(self):
        return render_template("home.html")
    
    
    # @app.route('/logout')
    # def logout():
    #     session.pop('logged_in', None)
    #     flash('You were logged out')
    #     return redirect (url_for('log'))