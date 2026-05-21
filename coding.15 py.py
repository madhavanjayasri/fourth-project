def caesar_encrypt(text, shift):
    encrypted_text = ""
    
    for char in text:
        if char.isupper():
            encrypted_text += chr((ord(char) + shift - 65) % 26 + 65)

        elif char.islower():
            encrypted_text += chr((ord(char) + shift - 97) % 26 + 97)
            
        else:
            encrypted_text += char
            
    return encrypted_text

if __name__ == "__main__":
    print("--- Caesar Cipher Encryption ---")
    message = input("Enter the message to encrypt: ")
    
    try:
        shift_key = int(input("Enter the shift key (number): "))
    
        cipher_text = caesar_encrypt(message, shift_key)
        
        print(f"\nOriginal Message: {message}")
        print(f"Encrypted Message: {cipher_text}")
        
    except ValueError:
        print("Please enter a valid integer for the shift key.")
