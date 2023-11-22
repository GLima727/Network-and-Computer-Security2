import hmac
import hashlib
import base64
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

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
    with open('src/keys/public_key.pem', 'wb') as f:
        f.write(public_key)

    with open('src/keys/private_key.pem', 'wb') as f:
        f.write(private_key)

    print("Public and Private keys generated successfully.")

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

