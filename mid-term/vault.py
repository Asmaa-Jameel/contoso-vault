from caesar import decrypt, encrypt


def create_document(
    documents: list[dict],
    title: str,
    body: str,
    key: int,
) -> dict:
    document: dict = {
        "id": len(documents) + 1,
        "title": title,
        "body": encrypt(body, key),
        "check": encrypt("CONTOSO-VAULT", key),
    }
    documents.append(document)

    return document


# 1. check_key function - checks if the given key is correct or not

def check_key (document: dict ,key: int) -> bool:
  result: str = decrypt(document["check"],key)
  if result == "CONTOSO-VAULT":
    return True
  else: 
    return False


# 2. find_document function - finds the document corresponding to the given "ID" in the list of dictioneries 

def find_document(documents: list[dict], number: int) -> dict | None:
    for document in documents:
        if document["id"] == number:
            return document
    else: 
        return

if __name__ == "__main__":
    documents: list[dict] = []

    while True:
        print("1. Create")
        print("2. List")
        print("3. Read")
        print("4. Quit")
        choice: str = input("Choice: ")

        if choice == "1":
            title: str = input("Title: ")
            body: str = input("Body: ")
            key: int = int(input("Key: "))

            while (key < 1) or (key > 25):               
                print(" Key must be from 1 to 25")
                key: int = int(input("Key: "))

            document: dict = create_document(documents, title, body, key)
            number: int = document["id"]
            print(f"Saved document {number}.")

            
        elif choice == "2":
            if len(documents) == 0:
                print("No documents.")
            else:
                for document in documents:
                    number = document["id"]
                    title = document["title"]
                    print(f"{number}. {title}")

# 4. Read choice 3

        elif choice == "3":
            number: int = int (input("ID: "))
            document = find_document(documents,number)
            if document == None:                                         # if not document["id"] == number: (did not work - error when there is no document at all)
                print("No such document.")
            
            else:
                wrong_attempt: int = 0

                while wrong_attempt < 3:   
                    key: int = int(input("Key: "))
                    if check_key(document,key) == True:
                        body: str = decrypt(document["body"],key)
                        print("Body:",body)
                        break  

                    else:
                        print("Wrong key")
                        wrong_attempt += 1
                        if wrong_attempt >= 3:
                            print("Too many attempts.")      
                            break


        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")
