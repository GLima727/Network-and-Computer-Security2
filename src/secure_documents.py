import json

from datetime import datetime
from algos import generate_signature, encrypt_with_public_key, decrypt_with_private_key, check_security
from exceptions.chefLock_exceptions import UnprotectedDocumentException

def readJSONFromFile(file_path):
    try:
        with open(file_path, 'r') as file:
            return json.load(file)

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return 
    except json.JSONDecodeError as e:
        print(f"Error decoding JSON in file {file_path}: {e}")
        return

def writeJSONToFile(file_path, data):
    try:
        with open(file_path, 'w') as file:
            json.dump(data, file, indent=4)

    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return 

def protect(file_path, private_key_path, public_key_path, output_file_path):
        try:
            json_object = readJSONFromFile(file_path)
            mealVoucher = json_object.get("restaurantInfo", {}).get("mealVoucher")
            
            if mealVoucher is not None:
                encrypted_mealvoucher = encrypt_with_public_key(mealVoucher, public_key_path)
                #convert the cipher to hexadecimal in order to be JSON-serializable
                json_object["restaurantInfo"]["mealVoucher"] = encrypted_mealvoucher.hex()

            # Add timestamp to the doc -> freshness
            json_object["timestamp"] = datetime.now().isoformat()

            # Generate and add digital signature to the doc -> authenticity
            signature = generate_signature(json.dumps(json_object), private_key_path)

            json_object["signature"] = signature

            # Write JSON object with security to the document
            writeJSONToFile(output_file_path, json_object)

            print(f"The document {file_path} is protected!")

        except Exception as e:
            print(e)
            return


def check(file_path, key_path):
    try:
        json_object = readJSONFromFile(file_path)

        if "signature" not in json_object or "timestamp" not in json_object:
            raise UnprotectedDocumentException()

        # Store received hmac from document if exists
        signature_received = json_object["signature"]

        # Remove hmac from object
        json_object.pop("signature")

        # Verify if document is protected
        check_security(signature_received, json_object, key_path)

        print("Document is protected!")
    
    except Exception as e:
            print(e)
            return
    

def unprotect(file_path, key_path, output_file_path):
        try:
            json_object = readJSONFromFile(file_path)

            mealVoucher = json_object.get("restaurantInfo", {}).get("mealVoucher")
            
            if mealVoucher is not None:
                decrypted_mealvoucher = decrypt_with_private_key(mealVoucher, key_path)
                json_object["restaurantInfo"]["mealVoucher"] = decrypted_mealvoucher

            #Remove timestamp and hmac
            if "signature" and "timestamp" in json_object:
                json_object.pop("signature")
                json_object.pop("timestamp")
            
            # Write JSON object without security to the document
            writeJSONToFile(output_file_path, json_object)
            
            print(f"The document {file_path} is not protected!")
        
        except Exception as e:
            print(e)
            return
        
def help():
    print(f"Help for ChefLock:")
    print(f"ChefLock help - Print this help message")
    print(f"ChefLock protect (input-file) (key) (output-file) ... - Protect the input file")
    print(f"ChefLock check (input-file) (key) - Check the input file for protection")
    print(f"ChefLock unprotect (input-file) (key) (output-file) ... - Unprotect the input file")