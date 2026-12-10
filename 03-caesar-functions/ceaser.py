

# --- wrap around ✅ Uppercase letter ✅ lowercase letter ✅ characters (ignored) ✅ All using the functions ✅---

Alphabet_size: int =  26

message: str = input("Message: ")
key: int = int(input ("Key: "))

# shifting functions

# ciphertext = ""

def shift_char(character: str, key: int) -> str :

        if -25<= key <= 25:

            if ("A" <= character <= "Z"):
                shifted: int = ord(character) + key

                if shifted > ord("Z"):  
                    shifted -= Alphabet_size
                    character = chr(shifted)
                elif shifted < ord("A"):  
                    shifted += Alphabet_size
                    character = chr(shifted)
                else:
                    character = chr(shifted)

            elif ("a" <= character <= "z"):
                shifted: int = ord(character) + key

                if shifted > ord("z"):
                    shifted -= lphabet_size
                    character = chr(shifted)
                elif shifted < ord("a"):  
                    shifted += Alphabet_size
                    character = chr(shifted)
                else:
                    character = chr(shifted)

            else:
                return character

            return character
        
        else:
             return ""
    
# ciphertext: str = shift_char("A",-30)
# print ("Ciphertext :" , ciphertext)




# -- Encrypt function --

def encrypt (message: str, key: int) -> str :
        ciphertext = ""
        for character in message: 
            ciphertext += shift_char(character,key)
        return ciphertext 

ciphertext: str = encrypt(message, key)
print ("Ciphertext:" , ciphertext)



# -- Decrypt function --

def decrypt (ciphertext: str, key: int) -> str :
     return encrypt(ciphertext, -key)
     
        # plaintext = ""
        # for character in ciphertext: 
        #     plaintext += encrypt(character,-key)
        # return plaintext 

plaintext: str = decrypt(ciphertext, key)
print ("Plaintext:" , plaintext)


assert message == plaintext







