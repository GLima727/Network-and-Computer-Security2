from secure_documents import *
from algos import generate_RSA, generate_symmetric_key
import sys

def handle_help():
    # Logic for help command
    help()

def handle_protect(input_file, key, public_key, output_file):
    # Logic for protect command
    print("Executing protect() command...")
    protect(input_file, key, public_key, output_file)

def handle_check(input_file, key):
    # Logic for check command
    print("Executing check() command...")
    check(input_file, key)

def handle_unprotect(input_file, key, output_file):
    # Logic for unprotect command
    print("Executing unprotect() command...")
    unprotect(input_file, key, output_file)

def main():
    if len(sys.argv) < 2 or sys.argv[1] != "ChefLock":
        print("Usage: python main.py ChefLock command [arguments ...]")
        sys.exit(1)

    command = sys.argv[2]

    if command == "help":
        handle_help()
    elif command == "protect" and len(sys.argv) == 7:
        handle_protect(sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
    elif command == "check" and len(sys.argv) == 5:
        handle_check(sys.argv[3], sys.argv[4])
    elif command == "unprotect" and len(sys.argv) == 6:
        handle_unprotect(sys.argv[3], sys.argv[4], sys.argv[5])
    elif command == "key_gen" and len(sys.argv) == 3:
        generate_symmetric_key()
    elif command == "rsa_key_gen" and len(sys.argv) ==3:
        generate_RSA()
    else:
        print(f"Invalid command or arguments. Use 'python main.py ChefLock help' for help.")

if __name__ == "__main__":
    main()
