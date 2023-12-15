from __future__ import print_function, unicode_literals
import json
import connection_interface

from PyInquirer import prompt
from prompt_toolkit.validation import Validator, ValidationError
from examples import custom_style_2
from security_library.algos import generate_signature

restaurants = []
who = ""

class ReviewValidator(Validator):
    def validate(self, number):
        try:
            int(number.text)
        except ValueError:
            raise ValidationError(
                message='Please enter an integer',
                cursor_position=len(number.text))  # Move cursor to end
        
        if not (0 <= int(number.text) <= 10):
                raise ValidationError(
                message='Please enter an integer between 0 and 10',
                cursor_position=len(number.text))  
       

def list_users(answers):
    users = connection_interface.listUsers()
    user_list = []
    for user in users:
        user_list += [user["User Name"] ,]
    return user_list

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
        global who 
        who = answers["username"].lower()
        print(who)

    return status_code
    
def options():
    questions = [
    {
        'type': 'list',
        'name': 'option',
        'message': 'What do you want to do',
        'choices' : [
            'View Restaurants',
            'View vouchers',
            'Review restaurant',
            'Transfer Voucher',
            'Use Voucher',
            'Exit'
        ]
    }
    ]
    answers = prompt(questions, style=custom_style_2)

    if answers["option"] == 'View Restaurants':
        json_object = connection_interface.vouchers()
        data = ""
        for obj in json_object:
            obj = json.loads(obj["Text"])
            data += obj["restaurantInfo"]["restaurant"]
            data += '\n'
            global restaurants
            if (obj["restaurantInfo"]["restaurant"] not in restaurants):
                restaurants += [obj["restaurantInfo"]["restaurant"] ,]
        print(data)
        return 1
        

    elif answers["option"] == 'View vouchers':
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
        return 1
    
    elif answers["option"] == 'Review restaurant':
        review_restaurant()
        return 1
    elif answers["option"] == 'Transfer Voucher':
        transfer_voucher()
        return 1
    elif answers["option"] == 'Exit':
        return -1

def review_restaurant():
    questions = [
    {
        'type': 'list',
        'name': 'restaurant',
        'message': 'Choose the restaurant you want to review',
        'choices' : restaurants
    }, 
    {
        'type': 'input',
        'name': 'review',
        'message': 'Insert the review number (From 0 to 10)',
        'validate': ReviewValidator
    },
    ]
    answers = prompt(questions, style=custom_style_2)

    obj = {"restaurant": answers["restaurant"],"review": answers["review"]}

    #key = '/home/bino/Desktop/Proj/t18-tiago-manuel-guilherme/src/keys/users/user1/private_key.pem'
    key = 'keys/users/user1/private_key.pem'

    signature = generate_signature(json.dumps(obj),key)
    obj["signature"] = signature

    status_code = connection_interface.review(obj["restaurant"], obj["review"], obj['signature'])
    
    if (status_code == 200):
        print("Review submitted")
    else:
        print("Error when submitting the review")

def transfer_voucher():
    questions = [
        {
            'type': 'list',
            'name': 'User',
            'message': 'Choose the user you want to transfer the Voucher to',
            'choices' : list_users,
        },
        ]
    
    answers = prompt(questions, style=custom_style_2)

    print(answers["User"])


if __name__ == "__main__":
    result = login()

    if result == 200:
        answer = options()
        while (answer == 1):
            input("Press Enter to continue")
            answer = options()
    elif result == 401:
        print("Wrong credentials")
    else:
        print("Problem with the Server")