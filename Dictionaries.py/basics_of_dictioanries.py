dictionary = { "Name" :"Alex" , "Age" :  25 , "Place" : "Delhi" ,}
print(dictionary["Name"])

# Append to dictionary
dictionary["Hello"] = "World"  

# Editing in dictionary

print(dictionary) #Output = 'Name': 'Alex', 'Age': 25, 'Place': 'Delhi', 'Hello': 'World'}
dictionary["Name"] = "John"
print(dictionary) #{Output = 'Name': 'John', 'Age': 25, 'Place': 'Delhi', 'Hello': 'World'}


#Looping through a dictionary

for i in dictionary:
    print(i , " : " ,dictionary[i])






    
