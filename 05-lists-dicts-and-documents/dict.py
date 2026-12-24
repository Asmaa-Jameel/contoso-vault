 
ticket: dict = {
    "route":"Kandy",
    "seats": 3,
    "fare": 450,
}

print (ticket["route"])      


ticket["seats"] = 5             # update the value in the "seats" to 5
print (ticket["seats"])


# ----------------------------------------------------------------------------------


# Disctionaries

document_1: dict = {
    "id": 1,
    "title": "First document",
    "body": "Today is a good day!",
}

document_2: dict = {
    "id": 2,
    "title": "Second document",
    "body": "Hey, Nice to meet you!",
}

document_3: dict = {
    "id": 3,
    "title": "Last document",
    "body": "See you next time!",
}

# List of dictionaris -> A list consists of multiple dictionaries

documents: list = [document_1,document_2,document_3]
print (documents[1])   # Prints - document_2

# Having the dictionaris inside the lists 

documents: list = [
    {
    "id": 1,
    "title": "First document",
    "body": "Today is a good day!",
    },
    {
    "id": 2,
    "title": "Second document",
    "body": "Hey, Nice to meet you!",
    },
    {
    "id": 3,
    "title": "Last document",
    "body": "See you next time!",
    },
]

print (documents[2])                 # prints document_3

print (documents[2]["title"])        # print the "title" of "document_3" -> Last document

documents[0]["id"] = 4             # Change the ID of "documet_1" to 4
print(documents[0]["id"])      # -> prints id = 4 for the "document_1"

print (documents)


# f-strings

name = "Asma"
age = 23

print ("Hi Asma, you are 23!")
print ("Hi" , name, "you are", age,"!")

# f-strings
print (f"Hi {name}, you are {age}!")

