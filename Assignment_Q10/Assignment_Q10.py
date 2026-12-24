print("1.Write a program which accepts one number and prints multiplication table of that number")

y = int(input("Enter any number : "))

for i in range(1,11):
    print(y*i)

print("\n 2.Write a program which accepts one number and prints sum of first N natural numbers")

y = int(input("Enter any number : "))
total=0

for i in range(1,y+1):
    total=total+i

print ("Sum is : ", total)

print("\n 3.write a program which accepts one number and prints factorial of that number.")

y = int(input("Enter any number : "))
factorial=1

for i in range(1,y+1):
    factorial=factorial*i

print ("factorial is : ", factorial)

print("\n 4.write a program which accepts one number and prints all even numbers till that number")

y = int(input("Enter any number : "))

for i in range(2,y+1,2):
    print(i)

print("\n 5.write a program which accepts one number and prints all odd numbers till that number")

y = int(input("Enter any number : "))

for i in range(1,y+1,2):
    print(i)







