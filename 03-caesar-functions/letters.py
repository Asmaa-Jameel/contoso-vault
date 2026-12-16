
# -- a function that counts the letters in a message --

message: str = input("Message: ")

def count_letters(message: str) -> int:
    count:int  = 0
    for character in message:
        if character.isalpha() :          # if ("A" <= character <= "Z") or ("a" <=character <= "z") :
            count +=  1
    return count

# count:int = count_letters(message)
# print ("Letters: ", count)

print ("Letters:", count_letters(message))