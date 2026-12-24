print("\n 1.Write a program which contains one function named as Display() that prints 'Jay Ganesh' on Console.")

def Display():
    print("Jay Ganesh...")

Display()

print("\n 2.Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number \n Input :10 20 \n Output:20 is greater")

def ChkGreater(a,b):
    if a > b:
        return a
    else:
        return b


x = float(input("Enter First number : "))
y = float(input("Enter Second number : "))
z = ChkGreater(x,y)
print(z,"is greater")

print("\n\n 3.Write a program which accepts one number and prints square of that number. input ==5,output=25")

x = float(input("Enter number : "))
x = x * x
print("Square of the number : ", x)

print("\n\n 4.write a program which accepts one number and prints cube of that number.")

x = float(input("Enter number : "))
x = x ** x
print("Cube of the number : ",x)

print("\n\n 5.Write a program which accepts one number and checks whether it is divisible by 3 and 5")

x = int(input("Enter number : "))
if (x % 3 == 0 and x % 5 == 0):
    print("Divisible by 3 & 5")
else:
    print("not Divisible by 3 & 5")






