from functools import wraps
from flask import request, redirect

def require_login(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth = request.cookies.get("login_cookie")
        if auth != None:      #  if 'logged_in' in session:
            return f(*args, **kwargs)
        return redirect("/")
    return wrapper