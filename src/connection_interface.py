import requests
from requests.packages.urllib3.exceptions import InsecureRequestWarning

# Suppress only the InsecureRequestWarning
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

link = "https://192.168.0.10:8000"

s = requests.Session()
s.cert = ('ssl/user.crt', 'ssl/user.key')
s.verify = False  # Only add this line if you have a self-signed certificate

def login(username, password):
    data = {"usr": username, "pswd": password}
    response = s.post(link + "/login", json=data, verify=False)
    return response

def vouchers():
    headers = {'Accept': 'application/json'}
    response = s.get(link + '/documents', headers=headers, verify=False)
    return response.json()

def review(restaurant, review, signature):
    data = {"restaurant": restaurant, "review" : review, "signature" : signature}
    response = s.post(link + "/review", json=data, verify=False)
    return response.json()

def listReviews(restaurant):
    data = {"restaurant": restaurant}
    response = s.get(link + "/reviews", json=data, verify=False)
    return response.json()

def listUsers():
    headers = {'Accept': 'application/json'}
    response = s.get(link + '/users', headers=headers, verify=False)
    return response.json()

def use_voucher(restaurant):
    data = {"restaurant" : restaurant}
    response = s.delete(link + '/voucher', json=data, verify=False)
    return response.json()

def transfer_voucher(restaurant, voucher, user, signature):
    data = {"restaurant" : restaurant, "voucher" : voucher, "user": user, "signature" : signature}
    response = s.put(link + "/transfer_voucher", json=data, verify=False)
    return response.json()

def requestUserPublicKey(user):
    data = {"user" : user}
    response = s.get(link + "/user", json=data, verify=False)
    return response.json()

def requestRestaurantPublicKey(restaurant):
    data = {"restaurant" : restaurant}
    response = s.get(link + "/restaurant", json=data, verify=False)
    return response.json()


