def add_print(a, b):
    print(a + b)        # Displays 8, returns None

def add_return(a, b):
    return a + b        # Returns 8 to the caller

r1 = add_print(5, 3)    # Prints: 8
print("r1 =", r1)       # r1 = None

r2 = add_return(5, 3)
print("r2 =", r2)       # r2 = 8
print("r2 + 2 =", r2 + 2)  # r2 + 2 = 10