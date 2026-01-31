#these sre the everything about strings which i studied today.

message = 'Rahma\'s world'
print(message)

message2 = "Rahma's world"
print(message2)

message3 = """Oggy and the coackroaches was a very famous cartoon in past years."""
print(message3)

# know the length of strings
message4 = """Oggy and the coackroaches was a very"""
print(len(message4))

message5 ='Hello world'
print(message5[0])  # H

# Slicing strings
message6 = 'Hello world'
print(message6[0:5]) # Hello

print(message6[6:11]) # world

print(message6[:5]) # Hello

print(message6[6:]) # world

# uppercase and lowercase
message7 = 'Hello World'
print(message7.upper())  # HELLO WORLD
print(message7.lower())  # hello world

#counting substrings
message8 ='Hello World'
print(message8.count('Hello'))  # 1
print(message8.count('l'))     # 3

#finding index of substring
message9 = 'Hello World'
print(message9.find('World'))  # 6
print(message9.find('o'))      # 4
print(message9.find('Python'))  # -1

# Replace method
message10 = 'Hello World'
message10.replace('World', 'Rahma')
print(message10)  # Hello World
# it is giving same output beacuse it is still taking that old message value so we have to reassign it
message10 = message10.replace('World', 'Rahma')
print(message10)  # Hello Rahma

#concatenation
greeting = 'Hello'
name = 'Rahma'
message11 = greeting + name
print(message11)  # HelloRahma

message12 = greeting + ', ' + name
print(message12)  # Hello, Rahma

message13 = '{}, {}. Welcome!'.format(greeting, name)
print(message13)  # Hello, Rahma. Welcome!

message14 = f'{greeting}, {name}. Welcome!'
print(message14)  # Hello, Rahma. Welcome! #it print the same thing but this fstring method is more efficient and easy to read and we can also use other expressions inside {}
message15 = f'{greeting}, {name.upper()}. Welcome!'
print(message15)  # Hello, RAHMA. Welcome!

#dir and help functions
greeting2 = 'Hello'
name2 = 'Rahma'
print(dir(greeting2))  # it will give all the methods that can be used with string type and in the given list we can see the methods which we have used above like upper, lower, replace, find etc.

print(help(str))  # it will give the documentation of string type and all the methods that can be used with string type along with their description.

print(help(str.lower))  # it will give the documentation of lower method along with its description and how to use it.

#so the dir and help method gives the broad overcview of all the methods that are available to you without going online.