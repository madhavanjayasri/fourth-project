def custom_caesar(text, shift, alphabet, mode='encrypt'):
    result = ""
    alphabet_size = len(alphabet)
    
    if mode == 'decrypt':
        shift = -shift
        
    for char in text:
        if char in alphabet:
            current_index = alphabet.index(char)
            new_index = (current_index + shift) % alphabet_size
            result += alphabet[new_index]
        else:
            result += char
            
    return result

if __name__ == "__main__":
    print("--- Task 18: Custom Alphabet Caesar Cipher ---")
    
    custom_alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    print(f"Active Custom Alphabet Set:\n{custom_alphabet}\n")
    
    user_message = input("Enter your message: ")
    
    try:
        shift_key = int(input("Enter the shift key (number): "))
        
        encrypted = custom_caesar (user_message, custom_alphabet)
