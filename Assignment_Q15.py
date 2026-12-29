from functools import reduce

print("\n 1. Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
squares = list(map(lambda x: x * x, nums))
print("List of squares:", squares)

print("\n 2. Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
evens = list(filter(lambda x: x % 2 == 0, nums))
print("List of even numbers:", evens)

print("\n 3. Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
odds = list(filter(lambda x: x % 2 != 0, nums))
print("List of odd numbers:", odds)

print("\n 4. Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
total = reduce(lambda a, b: a + b, nums)
print("Addition of all elements:", total)

print("\n 5. Write a lambda function using reduce() which accepts a list of numbers and returns the maximum element.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
maximum = reduce(lambda a, b: a if a > b else b, nums)
print("Maximum element:", maximum)

print("\n 6. Write a lambda function using reduce() which accepts a list of numbers and returns the minimum element.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
minimum = reduce(lambda a, b: a if a < b else b, nums)
print("Minimum element:", minimum)

print("\n 7. Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.")
n = int(input("Enter number of strings: "))
strings = [input(f"Enter string {i+1}: ") for i in range(n)]
long_strings = list(filter(lambda s: len(s) > 5, strings))
print("Strings with length greater than 5:", long_strings)

print("\n 8. Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
div_3_and_5 = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, nums))
print("Numbers divisible by both 3 and 5:", div_3_and_5)

print("\n 9. Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
product = reduce(lambda a, b: a * b, nums)
print("Product of all elements:", product)

print("\n 10. Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.")
n = int(input("Enter number of elements: "))
nums = [int(input(f"Enter element {i+1}: ")) for i in range(n)]
even_count = len(list(filter(lambda x: x % 2 == 0, nums)))
print("Count of even numbers:", even_count)
