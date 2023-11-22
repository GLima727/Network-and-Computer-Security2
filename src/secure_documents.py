import json

from datetime import datetime
from algos import generate_hmac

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

def protect(file_path, key_path):
        try:
            json_object = readJSONFromFile(file_path)

            # TODO json["mealvoucher"] encryption with receiver public key

            # Add timestamp to the doc -> freshness
            json_object["timestamp"] = datetime.now().isoformat()
        
            # Generate and add hmac to the doc -> authenticity
            hmac = generate_hmac(json.dumps(json_object), key_path)
            json_object["hmac"] = hmac

            # Write JSON object with security to the document
            with open(file_path, 'w') as file_writer:
                json.dump(json_object, file_writer, indent=4)

            print(f"The document {file_path} is protected!")

        except Exception as e:
            print(e)
            return


def check(file_path, key_path):
    try:
        json_object = readJSONFromFile(file_path)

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
        try:
            json_object = readJSONFromFile(file_path)

            # TODO json["mealvoucher"] decryption with receiver private key

            # Write JSON object without security to the document
            with open(file_path, 'w') as file_writer:
                json.dump(json_object, file_writer, indent=4)
            
            print(f"The document {file_path} is not protected!")
        
        except Exception as e:
            print(e)
            return