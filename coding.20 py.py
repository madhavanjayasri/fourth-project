import base64
import hashlib
import random
import secrets
import string


def generate_password(length=12):
    """Generates a secure random password."""
    if length < 4:
        return "Error: Length must be at least 4."

    # Ensure at least one character from each category
    alphabet = string.ascii_letters + string.digits + string.punctuation
    password = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation),
    ]

    # Fill the rest of the password length randomly
    password += [secrets.choice(alphabet) for _ in range(length - 4)]

    # Shuffle to ensure randomness
    random.shuffle(password)
    return "".join(password)


def hash_text_sha256(text):
    """Hashes the given text using SHA-256."""
    sha256_hash = hashlib.sha256(text.encode())
    return sha256_hash.hexdigest()


def base64_encode(text):
    """Encodes text to Base64."""
    encoded_bytes = base64.b64encode(text.encode("utf-8"))
    return encoded_bytes.decode("utf-8")


def base64_decode(encoded_text):
    """Decodes text from Base64."""
    try:
        decoded_bytes = base64.b64decode(encoded_text.encode("utf-8"))
        return decoded_bytes.decode("utf-8")
    except Exception:
        return "Error: Invalid Base64 string."


def main():
    while True:
        print("\n" + "=" * 35)
        print("        CLI SECURITY TOOL        ")
        print("=" * 35)
        print("1. Generate Secure Password")
        print("2. Hash Text (SHA-256)")
        print("3. Base64 Encode")
        print("4. Base64 Decode")
        print("5. Exit")
        print("=" * 35)

        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            try:
                length = int(
                    input("Enter password length (default 12): ") or 12
                )
                print(f"\nGenerated Password: {generate_password(length)}")
            except ValueError:
                print("\n[!] Please enter a valid number.")

        elif choice == "2":
            text = input("Enter text to hash: ")
            print(f"\nSHA-256 Hash: {hash_text_sha256(text)}")

        elif choice == "3":
            text = input("Enter text to encode: ")
            print(f"\nBase64 Encoded: {base64_encode(text)}")

        elif choice == "4":
            text = input("Enter Base64 string to decode: ")
            print(f"\nDecoded Text: {base64_decode(text)}")

        elif choice == "5":
            print("\nExiting CLI Security Tool. Stay safe!")
            break

        else:
            print("\n[!] Invalid choice. Please select between 1 and 5.")


if __name__ == "__main__":
    main()
