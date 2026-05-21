def caesar_decrypt(text, shift):
    decrypted_text = ""
    
    for char in text:
        if char.isupper():
            decrypted_text += chr((ord(char) - shift - 65) % 26 + 65)
            
        elif char.islower():
            decrypted_text += chr((ord(char) - shift - 97) % 26 + 97)
            
        else:
            decrypted_text += char
            
    return decrypted_text

if __name__ == "__main__":
    print("--- Caesar Cipher Decryption ---")
    
    message = input("Enter the message to decrypt: ")
    
    try:
        shift_key = int(input("Enter the shift key (number): "))
        
        original_message = caesar_decrypt(message, shift_key)
        
        print(f"\nEncrypted Message: {message}")
        print(f"Decrypted Message: {original_message}")
        
    except ValueError:
        print("Please enter a valid integer for the shift key.")
