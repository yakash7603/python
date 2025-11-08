# Implict Type casting
x = 10 # int
y = 2.5 # float

sum = x + y # 10.0 + 2.5 = 12.5
print("Type of sum:",type(sum))

# explict type casting
value = "100" # string
num = int(value)
print ("Type of value: ",type(num))

F=float(value)
print ("Type of F: ",type(F))

price = 19.9
price_str = str(price)
print("price:",price_str)
print("Type of price_str:",type(price_str))