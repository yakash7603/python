#lower
original ="Hello World"
lowered = original.lower()
print("Lowercase:",lowered)

# upper method
uppered = original.upper()
print("Uppercase:",uppered)

#strip() method
messy = " python "
cleaned = messy.strip()
print("After strip:",cleaned)

#replace() method
text = "java is powerful"
updated = text.replace(  "Java",  "Python")
print("After replace:",updated)

#split() method
sentence = "python is easy to learn"
words = sentence.split()
print("split result:",words)

#find() method
text = "learning python is fun"
position = text.find ("python")
print("found at index:",position)

#title() method
heading = "welcome to python programming"
formatted = heading.title()
print("title case:",formatted)

#capitalize() method
msg = "hello WORLD"
cleaned = msg.capitalize()
print("capitalize:",cleaned)

#startswitch() method
greeting ="hello everyone"
print(greeting.startswith("hello"))
print(greeting.startswith("hi"))

#endswith() method
print(greeting.endswith("everyone"))
print(greeting.endswith("hello"))

#count() method
sentence = "python is easy. python is powerful.python is popular."
count = sentence.count("python")
print("total count:",count)

#isalpha() method
name = "python"
print(name.isalpha())

mixed ="python3"
print(mixed.isalpha())

#isdigit() method
num ="2025"
print(num.isdigit())

bad_input = "year2025"
print(bad_input.isdigit())

#isalumn() method
code  = "abc 123"
print(code.isalnum())

value = "abc 123"
print(value.isalnum())

#join() method
words = ["python","is","awesome"]
result = " " .join(words)
print(result)







