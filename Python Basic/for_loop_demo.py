fruits = ["apple","banana","orange","mango"]
for fruit in fruits:
    print(fruit)

for number in range(1,6):
    print(number) 

text ="Hello World"
for letter in text:
    print(letter)

#continue statement in for loop
fruits =["apple","banana","orange","mango"]
for fruit in fruits:
    if fruit == "banana":
        break
    print(fruit)

# continue statement
fruits = ["apple","banana","orange","mango"]
for fruit in fruits:
    if fruit == "banana":
        continue
    print(fruit)