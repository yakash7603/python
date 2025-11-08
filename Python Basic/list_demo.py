my_list=["apple","banana","mango"]
print(my_list)

numbers=[10,20,30,40]
print(numbers)

# mixed data types
mixed=["hello",99,3.14,True]
print(mixed)

# empty data types
empty_list=[]
print(len(empty_list))

# accessing elements from list -indexing
fruits=["apple","banana","mango","kiwi"]

# access first item
first_item=fruits[0]
print("first item:",first_item)

third_item=fruits[2]
print("third item:",third_item)

last_item=fruits[3]
print("last item:",last_item)

# access last item using negative index
last_item_alt =fruits[-1]
print("last item using negative index:",last_item_alt)

# updating list items
fruits = ["apple","banana","mango","cheery"]

fruits[1]="blueberry"
print(fruits)

fruits[-1]="kiwi"
print(fruits)

fruits[0]="grape"
print(fruits)

# adding item to a list

# create empty list
fruits=[]

# append method
fruits.append("apple")
fruits.append("banana")
fruits.append("mango")
print(fruits)

# insert method
fruits.insert(1,"orange")
print(fruits)

# extend method
fruits.extend(["mango","kiwi"])
print(fruits)


# removing items from list
colours=["red","green","blue","yellow","purple"]
print(colours)

# remove by value
colours.remove("green")
print(colours)

# remove by index-pop
colours.pop(2)
print(colours)

colours.pop()
print(colours)

# clear the list
colours.clear()
print(colours)