import sqlite3
from models.user import User

class UserRepository:

    def saveuser(self, user: User):
        connection = sqlite3.connect("mystore/database/database.db")
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO users(name, email, birthday, passw)
                VALUES(?, ?, ?, ?)
        """, (user.name, user.email, user.birthday, user.passw))
        connection.commit()
        connection.close()
        return "El usuario se guardo exitosamente."
    
    def login(self, user: User):
        connection = sqlite3.connect("mystore/database/database.db")
        cursor = connection.cursor()
        cursor.execute("""
            SELECT * FROM users WHERE email = ? AND passw = ?
        """, (user.email, user.passw))
        user = cursor.fetchone()
        connection.commit()
        connection.close()
        return user