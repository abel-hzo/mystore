class User:
    def __init__(self, name, email, birthday, passw, id: int = 0):
        self.id = id
        self.name = name
        self.email = email
        self.birthday = birthday
        self.passw = passw