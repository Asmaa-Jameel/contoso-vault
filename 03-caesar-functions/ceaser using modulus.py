
# --- wrap around ✅ Uppercase letter ✅ lowercase letter ✅ characters (ignored) ✅ All using the functions ✅---

alphabet_size: int =  26

message: str = input("Message: ")
key: int = int(input ("Key: "))

# --- shifting function ---

def shift_char(character: str, key: int) -> str :

        if ("A" <= character <= "Z"):
            shifted: int = ord(character) + key

            if shifted > ord("Z"):  
                shifted -= alphabet_size
                
            elif shifted < ord("A"):  
                shifted += alphabet_size
                
            else:
                character: str = chr(shifted)

        elif ("a" <= character <= "z"):
            shifted: int = ord(character) + key

            if shifted > ord("z"):
                shifted -= alphabet_size
                
            elif shifted < ord("a"):  
                shifted += alphabet_size
                
            else:
                character: str = chr(shifted)

        else:
            return character

        return chr(shifted)
        
    
# ciphertext: str = shift_char("A",-30)
# print ("Ciphertext :" , ciphertext)


# -- Encrypt function --

def encrypt (message: str, key: int) -> str :
        ciphertext: str = ""
        for character in message: 
            ciphertext += shift_char(character,key)
        return ciphertext 

ciphertext: str = encrypt(message, key)
print ("Ciphertext:" , ciphertext)



# -- Decrypt function --

def decrypt (ciphertext: str, key: int) -> str :
     return encrypt(ciphertext, -key)
     

plaintext: str = decrypt(ciphertext, key)
print ("Plaintext:" , plaintext)


assert message == plaintext






# Global variables can be used in the main program

# Local variables can be used in its own subprogram (i.e. its own function)

# Global variables can also be used within any subprogram; however:
# - If you're UPDATING a global variable, please specify
#   'global <variable_name>' at the top of the function
# - Otherwise (if you're only READING it), you can just
#   specify <variable_name>



# Global variables can be used in the main program

# Local variables can be used in its own subprogram (i.e. its own function)

# Global variables can also be used within any subprogram; however:
# - If you're UPDATING a global variable, please specify
#   'global <variable_name>' at the top of the function
# - Otherwise (if you're only READING it), you can just
#   specify <variable_name>
