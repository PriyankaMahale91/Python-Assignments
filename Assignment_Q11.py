print("1.Write a program which accepts one number and checks whether it is prime or not.")

x = int(input("Enter any number :"))

if x <=1:
    print("Not a prime number")
else:
    is_prime = True

    for i in range(2,x):
        if x%i==0:
            is_prime = False
            break

if is_prime:
    print("Prime")
else:
    print("Not Prime")

print("\n 2.Write a program which accepts one number and prints count of digits in that number.")

x = int(input("Enter any number :"))
count=0
if x==0:
    count=1
else:
    while x > 0:
        x = x // 10
        count = count + 1

print("Count : ",count)

print("\n 3.Write a program which accepts one number and prints sum of digits")

x = int(input("Enter any number :"))
total=0


while x > 0:
    digit = x % 10
    total = total + digit
    x = x // 10   # <-- Must be indented inside the while loop!

print("Sum : ",total)

print("\n 4.Write a program which accepts one number and prints reverse of that number:")

x = (input("Enter any number :"))

rev = ""

for i in x:
    rev = i + rev

print("Reserve:",rev)

print("\n 5.Write a program which accepts one number and checks whether it is palindrome or not")

num = int(input("Enter a number: "))
original = num
reverse = 0

while num > 0:
    digit = num % 10               # Get the last digit
    reverse = reverse * 10 + digit # Add it to the reversed number
    num = num // 10                # Remove the last digit

if original == reverse:
    print("It is a palindrome")
else:
    print("It is not a palindrome")



