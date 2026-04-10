# m03-Asst - Hashing & Encryption (Part 2)
# author: myb
# created: 2026-04-04  
# IDE: visual studio code
# program that generates SHA-256 hashes for input strings
# CODING ASSISTANCE was used in this program

# CodeAssist-AI: Used to explain how to write code for SHA-256 with a user input
import hashlib

#User input text for program to hash
user_text = input("Enter text to hash: ")

def generate_sha256(input_string):
    # Convert the string to bytes, then hash it
    sha256_hash = hashlib.sha256(input_string.encode())
    
    # Coverts the results as a hex string bc of .hexdigest() is used
    return sha256_hash.hexdigest()


# Outputs the user input as hash value
print(f"Hash: {generate_sha256(user_text)}")





