import requests

link = "http://192.168.0.10:8000"

s = requests.Session()

def login(username, password):
    data = {"usr": username, "pswd" : password}
    response = s.post(link + "/login", json=data)
    return response

def vouchers():
    headers = {'Accept': 'application/json'}
    response = s.get(link + '/documents', headers=headers)
    return response.json()

def review(restaurant, reviewStar, reviewText,signature):
    data = {"restaurant": restaurant, "reviewStar" : reviewStar, "reviewText" : reviewText, "signature" : signature}
    response = s.post(link + "/review", json=data)
    return response.json()

def listReviews(restaurant):
    data = {"restaurant": restaurant}
    response = s.get(link + "/reviews", json=data)
    return response.json()

def listUsers():
    headers = {'Accept': 'application/json'}
    response = s.get(link + '/users', headers=headers)
    return response.json()

def use_voucher(restaurant):
    data = {"restaurant" : restaurant}
    response = s.delete(link + '/voucher', json=data)
    return response.json()


