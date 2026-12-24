

def add_tax(fare: int) -> int:
    return fare + 100

# checks if the program running in fares.py itself?
# if yes it will print this 
# if not it wont print this statement, it'll just do the function only

if __name__ == "__main__" :
    print ("Test fare:", add_tax(900))
    