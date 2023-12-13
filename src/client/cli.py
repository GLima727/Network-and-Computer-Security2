from __future__ import print_function, unicode_literals
#from security_library.secure_documents import *
import json
import connection_interface
import pprint
from PyInquirer import prompt

from examples import custom_style_2

def login():
    questions = [
    {
        'type': 'input',
        'name': 'username',
        'message': 'What\'s your username',
    },

    {
        'type': 'password',
        'message': 'Enter your password',
        'name': 'password'
    }
    ]
    answers = prompt(questions, style=custom_style_2)

    print("Logging in ...")
    status_code = connection_interface.login(answers["username"], answers["password"])

    if status_code == 200:
        print("Welcome, {}".format(answers["username"]))

    return status_code
    
def options():
    questions = [
    {
        'type': 'list',
        'name': 'option',
        'message': 'What do you want to do',
        'choices' : [
            'View vouchers',
            'Review restaurant',
            'Transfer Voucher',
            'Use Voucher'
        ]
    }
    ]
    answers = prompt(questions, style=custom_style_2)

    if answers["option"] == 'View vouchers':
        json_object = connection_interface.vouchers()

        data = ""
        for obj in json_object:
            #TO DO: ver se está vazio
            obj = json.loads(obj["Text"])
            data += '\n'
            #TO DO: desencriptar
            data += obj["restaurantInfo"]["restaurant"] + ":"
            if ("mealVoucher" in obj["restaurantInfo"]):
                data += obj["restaurantInfo"]["mealVoucher"]
            data += '\n'
        print(data)

if __name__ == "__main__":
    result = login()

    if result == 200:
        options()
    elif result == 401:
        print("Wrong credentials")
    else:
        print("Problem with the Server")