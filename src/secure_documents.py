import json
import hmac
import hashlib

from datetime import datetime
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
        
        # TODO json["mealvoucher"] encryption with receiver public key

        # Add timestamp to the doc -> freshness
        json_object["timestamp"] = datetime.now().isoformat()

        try:
            # Generate and add hmac to the doc -> authenticity
            hmac = generate_hmac(json.dumps(json_object), key_path)
            json_object["hmac"] = hmac
        except Exception as e:
            print(e)
            return

        # Write JSON object with security to output_file
        with open(out_file, 'w') as file_writer:
           json.dump(json_object, file_writer, indent=4)

def check(message, received_signature, secret_key):
  
    # Generate the expected HMAC signature
    expected_signature = hmac.new(secret_key.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).hexdigest()

    # Compare the expected and received signatures
    if hmac.compare_digest(expected_signature, received_signature): 
        print("HMAC signature is authentic.")
    else: 
        print("HMAC signature is not authentic.")

def unprotect(file_path, key_path):
        json_object = {}

        try:
            with open(file_path, 'r') as file:
                json_object = json.load(file)
            
        except FileNotFoundError:
            print(f"File not found: {file_path}")
            return None
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON in file {file_path}: {e}")
            return None

        # TODO json["mealvoucher"] decryption with receiver private key


        # Write JSON object without security to file
        with open(file_path, 'w') as file_writer:
            file_writer(json.dump(json_object, indent=4))