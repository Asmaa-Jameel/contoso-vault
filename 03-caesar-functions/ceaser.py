
# --- wrap around ✅ Uppercase letter ✅ lowercase letter ✅ characters (ignored) ✅ All using the functions (strinf methods and modulus) ✅---

alphabet_size: int =  26

message: str = input("Message: ")
key: int = int(input ("Key: "))

# --- shifting function using string methods and modulus % ---

def shift_char(character: str, key: int) -> str : 

    start_upper: int = ord("A")
    start_lower: int = ord("a") 
        
    if not character.isalpha():
        return character

    else: 
        if character.isupper():
            postion: int = ord(character) - start_upper                   
            shifted_postion: int = start_upper + ((postion + key) % alphabet_size)
                                                                 
        else:          
            postion: int = ord(character) - start_lower                   
            shifted_postion: int = start_lower + ((postion + key) % alphabet_size)
    
    return chr(shifted_postion)


# -- Encrypt function --

def encrypt (message: str, key: int) -> str :
        ciphertext: str = ""
        for character in message: 
            ciphertext += shift_char(character,key)
        return ciphertext 

ciphertext: str = encrypt(message, key)
print ("Ciphertext:", ciphertext)


# # -- Decrypt function --

def decrypt (ciphertext: str, key: int) -> str :
     return encrypt(ciphertext, -key)
     
plaintext: str = decrypt(ciphertext, key)
print ("Plaintext:", plaintext)


assert message == plaintext





