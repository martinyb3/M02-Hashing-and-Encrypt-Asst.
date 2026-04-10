# m03-Asst - Hashing & Encryption (Part 3)
# author: myb
# created: 2026-04-04  
# IDE: visual studio code
# program of input text that is encrypted using Caesar cipher and decrypted
# CODING ASSISTANCE was used in this program

# CodeAssist-Internet: Used code from https://youtu.be/x71kJyNvB5o?si=zyqrRUpnrnd1wz_Q to get code to write encrypted code using Caesar cipher 
print()
print()

message = input("What message do you want to encrypt? Note, do not use spaces. ")
shift = 7

print()
print()

# Go through each of the letters in the message
for char in message:
    # Convert each character to the ASCII code
    char_code = ord (char)

    # Convert each character to the ASCII code with our shift value
    new_char_code = char_code + shift

    # Convert codes back to characters that includes our shift value
    new_char = chr(new_char_code)

    # print (char, char_code, new_char_code, new_char)

    print (new_char, end="")

print()
print()

print("Make sure you copy this code for decryption.")

print()
print()

# CodeAssist-AI: Used to write code for decryting user input
encrypted_message = input("Enter the message to decrypt: ")

print()
print()

# CodeAssist-AI: Used to write code for combining output lines of 49 and 60 
print(f"Original message from sender: ", end="")
for char in encrypted_message:
    # Convert character to ASCII code
    char_code = ord(char)
    
    # Subtract the shift to get the original code
    original_char_code = char_code - shift
    
    # Convert the code back to the original characters
    original_char = chr(original_char_code)
    
    print(original_char, end="")

print()
print()

