import hmac
import hashlib
import base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes

import json

import secrets

def generate_RSA():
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
    with open('keys/public_key.pem', 'wb') as f:
        f.write(public_key)

    with open('keys/private_key.pem', 'wb') as f:
        f.write(private_key)

    print("Public and Private keys generated successfully.")

def generate_symmetric_key(key_length=32):
    secret_key = secrets.token_bytes(key_length)

    with open('keys/secret_key.pem', 'wb') as f:
        f.write(secret_key)

    print("Secret key generated successfully.")

def generate_hmac(file_data, key_path):
    file_bytes = file_data.encode('utf-8')

    print(f"Reading key from {key_path}...")
    with open(key_path, 'rb') as key_file:
        key_bytes = key_file.read()

    print("Computing HMAC...")
    hmac_instance = hmac.new(key_bytes, file_bytes, hashlib.sha256)
    hmac_bytes = hmac_instance.digest()

    hmac_value = base64.b64encode(hmac_bytes).decode('utf-8')
    print(f"Generated HMAC: {hmac_value}")
    return hmac_value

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