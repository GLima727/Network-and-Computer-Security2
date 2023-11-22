import json
import time
import hmac
import hashlib

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.backends import default_backend
from algos import generate_hmac

def protect(file_path, key_path, out_file):

        file_data = {}

        try:
            with open(file_path, 'r') as file:
                file_data = json.load(file)
                
        except FileNotFoundError:
            print(f"File not found: {file_path}")
            return 
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON in file {file_path}: {e}")
            return
        
        # TODO -> add timestamp to document

        try:
            hmac = generate_hmac(json.dumps(file_data), key_path)
            file_data["hmac"] = hmac
        except Exception as e:
            print(e)
            return

        print(file_data)

        json_data = json.dumps(file_data).encode('utf-8')

        # Load the public key from a file (you can also load it from a string, database, etc.)
        with open('src/keys/public_key.pem', 'rb') as key_file:
            public_key = serialization.load_pem_public_key(
                key_file.read(),
                backend=default_backend()
            )

        # Encrypt the JSON data using the public key
        encrypted_data = public_key.encrypt(
            json_data,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=padding.Algorithm.SHA256),
                algorithm=padding.OAEPAlgorithm.SHA256,
                label=None
            )
        ) 

        with open('src/intro/outputs/encrypted_data.bin', 'wb') as file:
            file.write(encrypted_data)
        
        # Write JSON object to output_file
        with open(out_file, 'w') as file_writer:
            file_writer(json.dump(file_data, ident=4))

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
            file_writer(json.dump(file_data, ident=4))

def check(message, received_signature, secret_key):
  
    # Generate the expected HMAC signature
    expected_signature = hmac.new(secret_key.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).hexdigest()

    # Compare the expected and received signatures
    if hmac.compare_digest(expected_signature, received_signature): 
        print("HMAC signature is authentic.")
    else: 
        print("HMAC signature is not authentic.")