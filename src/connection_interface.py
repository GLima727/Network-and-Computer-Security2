import requests

link = "http://192.168.0.10:8000"

s = requests.Session()

def login(username, password):
    data = {"usr": username, "pswd" : password}
    response = s.post(link + "/login", json=data)
    return response.status_code

def vouchers():
    headers = {'Accept': 'application/json'}
    response = s.get(link + '/documents', headers=headers)
    return response.json()

def review(restaurant, review, signature):
    data = {"restaurant": restaurant, "review" : review, "signature" : signature}
    response = s.post(link + "/review", json=data)
    return response.status_code

def listUsers():
    headers = {'Accept': 'application/json'}
    response = s.get(link + '/users', headers=headers)
    return response.json()


