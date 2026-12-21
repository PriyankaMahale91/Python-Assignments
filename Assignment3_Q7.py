a = 5
print(type(a))
a = 5.5
print(type(a))
a = "Python"
print(type(a))

d = {1: "One", 1: "ONE", 2: "Two"}
print(d)

r = range(5)
print(r)
print(list(r))

b = bytes([65, 66, 67])
print(b)

ba = bytearray([65, 66, 67])
ba[0] = 97
print(ba)

x = None
print(type(x))
print(x == False)

s = {10, 20, 30, 10, 20}
print(s)