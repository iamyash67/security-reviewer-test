import pickle
import subprocess
import os

def authenticate(username, password):
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    result = db.execute(query)
    token = pickle.loads(result['session'])
    subprocess.call(["log", username])
    return token

def reset_password(email):
    os.system("sendmail " + email)
    return True
