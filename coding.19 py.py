import os
import json
from cryptography.fernet import Fernet

KEY_FILE = "secret.key"
DATA_FILE = "credentials.json"

def generate_and_save_key():
    """Generates a key and saves it to a file if it doesn't exist."""
    if not os.path.exists(KEY_FILE):
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
        print("[+] New encryption key generated and saved.")

def load_key():
    """Loads the encryption key from the current directory."""
    return open(KEY_FILE, "rb").read()

def load_credentials():
    """Loads existing encrypted credentials from the JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {}

def save_credentials(data):
    """Saves the credentials dictionary to the JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def add_credential(cipher_suite):
    """Encrypts and adds a new service credential."""
    service = input("Enter service name (e.g., Google, GitHub): ").strip().lower()
    username = input("Enter username: ").strip()
    password = input("Enter password: ").strip()

    if not service or not username or not password:
        print("[-] Error: Fields cannot be empty!")
        return

    encrypted_user = cipher_suite.encrypt(username.encode()).decode()
    encrypted_pass = cipher_suite.encrypt(password.encode()).decode()

    credentials = load_credentials()
    credentials[service] = {
        "username": encrypted_user,
        "password": encrypted_pass
    }
    save_credentials(credentials)
    print(f"[+] Credentials for '{service}' saved securely!")

def retrieve_credential(cipher_suite):
    """Retrieves and decrypts the credentials for a requested service."""
    service = input("Enter service name to look up: ").strip().lower()
    credentials = load_credentials()

    if service in credentials:
        try:
            enc_user = credentials[service]["username"].encode()
            enc_pass = credentials[service]["password"].encode()
            decrypted_user = cipher_suite.decrypt(enc_user).decode()
            decrypted_pass = cipher_suite.decrypt(enc_pass).decode()
            
            print("\n--- Credentials Found ---")
            print(f"Service:  {service.capitalize()}")
            print(f"Username: {decrypted_user}")
            print(f"Password: {decrypted_pass}")
            print("-------------------------")
        except Exception as e:
            print("[-] Error decrypting data. The key might be invalid.")
    else:
        print(f"[-] No credentials found for '{service}'.")

def main():
    print("=== Secure Credential Storage ===")
    generate_and_save_key()
    
    key = load_key()
    cipher_suite = Fernet(key)

    while True:
        print("\n1. Add Credential")
        print("2. Retrieve Credential")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_credential(cipher_suite)
        elif choice == "2":
            retrieve_credential(cipher_suite)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("[-] Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
