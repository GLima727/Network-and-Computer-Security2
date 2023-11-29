from datetime import datetime

import base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes

from exceptions.chefLock_exceptions import UnprotectedDocumentException

import json

import secrets

THRESHOLD = 3600

def generate_RSA(who):
    # Generate an RSA key pair
    key = rsa.generate_private_key(
        public_exponent=65537,  # Commonly used value for RSA
        key_size=2048,  # Key size in bits
        backend=default_backend()
    )

    # Get the public key in PEM format
    public_key = key.public_key().public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    # Get the private key in PEM format
    private_key = key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.TraditionalOpenSSL,
        encryption_algorithm=serialization.NoEncryption()
    )

    # Save the keys to files (optional)
    with open('keys/{}/public_key.pem'.format(who), 'wb') as f:
        f.write(public_key)

    with open('keys/{}/private_key.pem'.format(who), 'wb') as f:
        f.write(private_key)

    print("Public and Private keys generated successfully for {}.".format(who))

def generate_signature(file_data, private_key_path):
    file_bytes = file_data.encode('utf-8')

    print(f"Reading key from {private_key_path}...")
    with open(private_key_path, "rb") as key_file:
        private_key = serialization.load_pem_private_key(
            key_file.read(),
            password=None,
            backend=default_backend()
        )

    print(f"Signing the message")
    signature_bytes = private_key.sign(
        file_bytes,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()),
            salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256()
        )

    signature = base64.b64encode(signature_bytes).decode('utf-8')
    print(f"Generated Signature: {signature}")
    return signature

def check_security(signature_base64, json_object, public_key_path):

    print(f"Reading key from {public_key_path}...")
    with open(public_key_path, "rb") as key_file:
        public_key = serialization.load_pem_public_key(
            key_file.read(),
            backend=default_backend()
        )

    timestamp = json_object["timestamp"]

    print("Verifying Freshness")
    message_timestamp = datetime.fromisoformat(timestamp)
    timestamp_now = datetime.now()

    if (timestamp_now - message_timestamp).total_seconds() > THRESHOLD:
        print(f"The Freshness verification failed. The message is not authentic")
        raise UnprotectedDocumentException()
    else:
        print("Freshness was successfully verified")


    # Verifying Signature
    signature = base64.b64decode(signature_base64)

    message = json.dumps(json_object)
    
    try:
        print("Verifying Signature...")
        public_key.verify(
            signature,
            message.encode('utf-8'),
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()),
                salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256()
        )
        print("Signature is valid. The message is authentic.")
    except Exception as e:
        print(f"Signature verification failed. The message is not authentic")
        raise UnprotectedDocumentException()
        # missing return with document not secure exception

        

def encrypt_with_public_key(data, public_key_path):

    #convert the JSON dict to str
    jsondata = json.dumps(data)

    print(f"Reading key from {public_key_path}...")
    with open(public_key_path, "rb") as key_file:
        public_key = serialization.load_pem_public_key(
            key_file.read(),
            backend=default_backend()
        )

    ciphertext = public_key.encrypt(
        jsondata.encode('utf-8'),
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return ciphertext

def decrypt_with_private_key(ciphertext, private_key_path):

    print(f"Reading key from {private_key_path}...")
    with open(private_key_path, "rb") as key_file:
        private_key = serialization.load_pem_private_key(
            key_file.read(),
            password=None,
            backend=default_backend()
        )

    # Convert the hexadecimal string to bytes
    ciphertext_bytes = bytes.fromhex(ciphertext)

    # Decrypt the ciphertext
    decrypted_data = private_key.decrypt(
        ciphertext_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )

    # Convert the decrypted data to a JSON object
    json_object = json.loads(decrypted_data.decode('utf-8'))
    return json_object