# import add_tax function from the fares.py to the desk.py

# UNDERSTAND - eventhough we only import add_tax funtion from fares.py
# the ENTIRE MODULE RUNS before the imported function runs 


from fares import add_tax   

print ("fares:", add_tax(900))