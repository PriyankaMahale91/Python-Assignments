print("1.Write a program which accepts length and width of rectangle and prints area.")

length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))

area = length * width

print("Area of the rectangle:", area)

print("\n 2.Write a program which accepts radius of circle and prints area of circle.")

radius = float(input("Enter the radius of the circle: "))

area = 3.14 * radius * radius

print("Area of the circle:", area)

print("\n 3.Write a program which accepts one number and checks whether it is perfect number or not.")

num = int(input("Enter a number: "))

divisor_sum = 0

for i in range(1, num):
    if num % i == 0:
        divisor_sum = divisor_sum + i

if num > 0 and divisor_sum == num:
    print(num, "is a perfect number.")
else:
    print(num, "is not a perfect number.")

print("\n 4.Write a program which accepts one number and prints binary equivalent")

num = int(input("Enter a number: "))

binary = ""
temp = num

if temp == 0:
    binary = "0"
else:
    while temp > 0:
        remainder = temp % 2
        binary = str(remainder) + binary
        temp = temp // 2

print("Binary equivalent of", num, "is:", binary)

print("\n 5.Write a program which accepts marks and displays grade. ex >= distinction,>=60 first class,>=50 second class <50 fail")

marks = float(input("Enter your marks: "))

if marks < 0 or marks > 100:
    print("Invalid marks! Please enter a value between 0 and 100.")
elif marks >= 75:
    print("Distinction")
elif marks >= 60:
    print("First Class")
elif marks >= 50:
    print("Second Class")
else:
    print("Fail")

