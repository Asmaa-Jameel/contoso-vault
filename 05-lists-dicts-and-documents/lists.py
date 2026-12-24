
fares: list[int] = [300,450,250]        # Type hint -> list[int]

# 1. Indexing
print (fares[2])        # -> prints 250 (2-index of 250 in the list)

# 2. Appending
fares.append (600)      # -> append - Adds a value at the end of the list
print(fares)            # -> [300,450,250,600]

# 3. Calculate legnth
lenght = len(fares)     # -> len - how many values that are in the list
print(lenght)           # -> 4


# 4. Iterate over a list - LOOPing over a list

price: list[int] = [100,200,300,400,500]

for item in price:
    print(item)