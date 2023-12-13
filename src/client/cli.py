from __future__ import print_function, unicode_literals
from security_library.secure_documents import *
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

    print(answers["username"])
    print(answers["password"])
    print("Logging in ...")
    status_code = connection_interface.login(answers["username"], answers["password"])
    if status_code == 200:
        print("Logged in")
    else:
        print("Error: Logging in")
    
def options():
    questions = [
    {
        'type': 'list',
        'name': 'option',
        'message': 'What do you want to do',
        'choices' : [
            'View vouchers',
            'Give review',
            'Transfer Voucher',
            'Use Voucher'
        ]
    }
    ]
    answers = prompt(questions, style=custom_style_2)

    if answers["option"] == 'View vouchers':
        json_object = connection_interface.vouchers()
        # json_object = json.loads(json_data)

        #json_formatted_str = json.dumps(json_object, indent=2, separators=['\\'])
        pprint.pprint(json_object)

if __name__ == "__main__":
    login()
    options()