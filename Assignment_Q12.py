print("\n 1.Write a program which accepts one character and checks whether it is vowel or consonant")

ch = input("Enter a character: ").lower()

if len(ch) == 1 and ch.isalpha():
    if ch in "aeiou":
        print("Vowel")
    else:
        print("Consonant")
else:
    print("Please enter a single alphabet character.")

print("\n 2.Write a number which accepts one number and prints its factors")

num = int(input("Enter a number: "))

print("Factors of", num, "are:")

for i in range(1, num + 1):
    if num % i == 0:
        print(i)

print("\n 3.Write a program which accepts two numbers and prints addition, substraction, multiplication and division.")

num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))

a = num1 + num2
b = num1 - num2
c = num1 * num2

print(a)
print(b)
print(c)

if num2 != 0:
    print("Division:", num1 / num2)
else:
    print("Division: Cannot divide by zero")

print("\n 4.Write a program which accepts one number and prints that many numbers ")

n = int(input("Enter a number: "))

for i in range(1, n + 1):
    print(i)

print("\n 5.Write a program which accepts one number and prints that many numbers in reverse order")

n = int(input("Enter a number: "))

for i in range(n, 0, -1):
    print(i)

