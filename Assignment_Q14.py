print("\n 1.lambda function for accepts one number and returns square of that number.")

square = lambda x : x * x

y = int(input("Enter number:"))
res = square(y)
print("Square of given number : ",res)

print("\n 2.return cube of that number")

cube = lambda x : x * x * x

y = int(input("Enter number:"))
res = cube(y)
print("cube of given number : ",res)

print("\n 3.Accepts two numbers and returns maximum number.")

maximum = lambda x,y : x if x > y else y

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
res = maximum(a,b)
print("maximum number : ",res)

print("\n 4.Accepts two numbers and returns minimum number.")

minimum = lambda x,y : x if x < y else y

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
res = minimum(a,b)
print("minimum number : ",res)

print("\n 5.Accepts one number and returns true if number is even otherwise false")

even = lambda x : x % 2 == 0 

y = int(input("Enter number:"))

res = even(y)
print("Is number even:", res)

print("\n 6.Accepts one number and returns true if number is odd otherwise false")

odd = lambda x : not (x % 2 == 0 )

y = int(input("Enter number:"))

res = odd(y)
print("Is number odd:", res)

print("\n 7.accepts one number and returns true if divisible by 5.")

div5 = lambda x : (x / 5 == 0)

y = int(input("Enter number:"))

res = div5(y)
print("Is number divisible 5:", res)

print("\n 8.Accepts two numbers and returns addition.")

add = lambda x,y : x + y

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
res = add(a,b)
print("Addition : ",res)

print("\n 9.Accepts two numbers and returns Multiplication.")

mul = lambda x,y : x * y

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
res = mul(a,b)
print("Addition : ",res)

print("\n 10.accepts 3 numbers and returns largest number")

largest = lambda x, y, z: x if (x >= y and x >= z) else (y if y >= z else z)

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))
res = largest(a,b,c)
print("Largest Number : ",res)





