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
    print("--- Task 17: Decryption using Negative Shift ---")
    
    message = input("Enter the encrypted message: ")
    
    try:
        shift_key = int(input("Enter the original shift key (positive number): "))
        original_message = caesar_encrypt(message, -shift_key)
        
        print(f"\nInput Message: {message}")
        print(f"Decrypted Message: {original_message}")
        
    except ValueError:
        print("Please enter a valid integer for the shift key.")
