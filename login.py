import os

def login(username, password):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    result = db.execute(query)
    os.system("log " + username)
    return result
