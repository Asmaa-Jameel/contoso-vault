# import modules in the alphabatical order
#           so the d & e

from caesar import decrypt, encrypt

if __name__ == "__main__":

    while True:             # Infinite loop

        print ("1.Encrypt")
        print ("2.Dencrypt")
        print ("3.Quit")
        choice: str = input("choice: ")

        if choice == "1":
            message: str = input("Message: ")
            key: int = int(input("Key: "))
            ciphertext: str = encrypt (message,key)

            print ("Ciphertext:", ciphertext)

        elif choice == "2":
            ciphertext: str = input("Ciphertext: ")
            key: int = int(input("Key: "))
            plaintext: str = decrypt(ciphertext,key)

            print ("Plaintext:", plaintext)

        elif choice == "3":
            print ("Good bye")
            
            break                   # stopes the infinite loop 

        else:
            print("Invalid choice")