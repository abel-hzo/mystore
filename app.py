from flask import Flask, render_template, request, redirect
from models.user import User
from controllers.usercontroller import UserController
from repositories.userrepository import UserRepository

app = Flask(__name__)

@app.route("/")
def index():
    
    auth = request.cookies.get("login_cookie")
    if auth != None:
        return redirect("/home")

    # users = [
    #     User(name="Platon", email="platon@gmail.com", birthday="26/12/1995", passw="platon123"),
    #     User(name="Socrates", email="socrates@gmail.com", birthday="06/06/1985", passw="socratico"),
    #     User(name="Aristoteles", email="aristoteles@gmail.com", birthday="16/03/1990", passw="aristotelico"),
    #     User(name="Kant", email="kant@gmail.com", birthday="03/01/1984", passw="immanuel"),
    #     User(name="Descartes", email="descartes@gmail.com", birthday="21/04/1980", passw="rene"),
    # ]
    
    # repository = UserRepository()
    
    # for user in users:
    #     repository.saveuser(user)

    return render_template("index.html", params={"msg": "", "styles": ""})

if __name__ == "__main__":
    userRepository = UserRepository()
    app.add_url_rule("/login", view_func=UserController(userRepository).login, methods=["POST"])
    app.add_url_rule("/home", view_func=UserController(userRepository).home, methods=["GET"])
    app.run(debug=True, port=5000)