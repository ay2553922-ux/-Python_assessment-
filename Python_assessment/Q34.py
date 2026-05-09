"""Write a program to encrypt a message using Caesar Cipher technique and decrypt it back to the original message."""

# Program to encrypt and decrypt a message using Caesar Cipher
def caesar_cipher_encrypt(message, shift):
    encrypted_message = ""
    for char in message:
        if char.isalpha():  # Check if the character is an alphabet
            shift_amount = shift % 26
            if char.islower():
                encrypted_char = chr((ord(char) - ord('a') + shift_amount) % 26 + ord('a'))
            else:
                encrypted_char = chr((ord(char) - ord('A') + shift_amount) % 26 + ord('A'))
            encrypted_message += encrypted_char
        else:
            encrypted_message += char  # Non-alphabet characters remain unchanged
    return encrypted_message

def caesar_cipher_decrypt(encrypted_message, shift):
    decrypted_message = ""
    for char in encrypted_message:
        if char.isalpha():  # Check if the character is an alphabet
            shift_amount = shift % 26
            if char.islower():
                decrypted_char = chr((ord(char) - ord('a') - shift_amount) % 26 + ord('a'))
            else:
                decrypted_char = chr((ord(char) - ord('A') - shift_amount) % 26 + ord('A'))
            decrypted_message += decrypted_char
        else:
            decrypted_message += char  # Non-alphabet characters remain unchanged
    return decrypted_message
# Input message and shift value
original_message = input("Enter a message to encrypt: ")
shift_value = int(input("Enter the shift value: "))
# Encrypt the message
encrypted_message = caesar_cipher_encrypt(original_message, shift_value)
print("\nEncrypted Message:", encrypted_message)
# Decrypt the message back to original
decrypted_message = caesar_cipher_decrypt(encrypted_message, shift_value)
print("Decrypted Message:", decrypted_message)
#output:
#Enter a message to encrypt: Hello World
#Enter the shift value: 3
#Encrypted Message: Khoor Zruog
#Decrypted Message: Hello World
