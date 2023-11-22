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

def check(file_path, key_path):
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
    
    
    try:
        # Store received hmac from document if exists
        hmac_received = json_object["hmac"]

        # Remove hmac from object
        json_object.pop("hmac")

        # Compute document hmac
        hmac = generate_hmac(json.dumps(json_object), key_path)

        # Verify authenticity
        if hmac_received == hmac:
            print(f"The document {file_path} is authentic!")
        else:
            print(f"The document {file_path} is not authentic!")
            return
    
    except Exception as e:
            print(e)
            return
    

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