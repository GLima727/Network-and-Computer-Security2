from secure_documents import *

def handle_protect():
    # Logic for protect command
    print("Executing protect() command...")
    
    file_path = input("Insert the file path to protect:") 
    key_path = input("Insert the key file path:")
    out_file = input("Insert the destination file path:")

    protect(file_path,key_path,out_file)


def handle_check():
    # Logic for check command
    print("Executing check() command...")
    # Add your code for the check command here


def handle_unprotect():
    # Logic for unprotect command
    print("Executing unprotect() command...")
    # Add your code for the unprotect command here


def main():
    running = True

    while running:
        user_input = input("Enter a command (protect/check/unprotect/exit): ").lower().strip()

        if user_input == "protect":
            handle_protect()
        elif user_input == "check":
            handle_check()
        elif user_input == "unprotect":
            handle_unprotect()
        elif user_input == "exit":
            running = False
        else:
            print("Invalid command. Please enter protect/check/unprotect/exit.")

    print("Exiting the program.")


if __name__ == "__main__":
    main()
