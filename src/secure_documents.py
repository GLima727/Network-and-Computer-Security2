import json
import hmac
import hashlib
from datetime import datetime
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.backends import default_backend
from algos import generate_hmac

def protect(file_path, key_path, out_file):
        json_object = {}

        try:
            with open(file_path, 'r') as file:
                json_object = json.load(file)
        except FileNotFoundError:
            print(f"File not found: {file_path}")
            return 
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON in file {file_path}: {e}")
            return
        
        # TODO refactor with json["mealvoucher"] encryption, only the user can acess
        # lado do restaurante encrypta este parâmetro caso exista, com chave publica do user
        # user recebe data e desencrypta com a sua chave privada -> garantindo confidencialidade

        # Add timestamp to the doc -> freshness
        json_object["timestamp"] = datetime.now().isoformat()

        try:
            # Generate and add hmac to the doc -> authenticity
            hmac = generate_hmac(json.dumps(json_object), key_path)
            json_object["hmac"] = hmac
        except Exception as e:
            print(e)
            return

        # Write JSON object to output_file
        with open(out_file, 'w') as file_writer:
           json.dump(json_object, file_writer, indent=4)

def unprotect(file_path, key_path):
        
        file_data = {}

        try:
            with open(file_path, 'r') as file:
                file_data = json.load(file)
                
        except FileNotFoundError:
            print(f"File not found: {file_path}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON in file {file_path}: {e}")
            return None

        try:
            file_data["hmac"] = ""

        except Exception as e:
            print(e)
            return

        # Write JSON object to file
        with open(file_path, 'w') as file_writer:
            file_writer(json.dump(file_data, indent=4))

def check(message, received_signature, secret_key):
  
    # Generate the expected HMAC signature
    expected_signature = hmac.new(secret_key.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).hexdigest()

    # Compare the expected and received signatures
    if hmac.compare_digest(expected_signature, received_signature): 
        print("HMAC signature is authentic.")
    else: 
        print("HMAC signature is not authentic.")