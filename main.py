t = ()
print(t)

t = (10, 20, 30)
print(t)

t = (5, "Python", 2.8)
print(t)

t = ("cat", [3, 6, 9], (7, 8, 9))
print(t)

chars = ('p', 'e', 'r', 'm', 'i', 't')
print(chars[0])
print(chars[-1])

nested = ("mouse", [8, 4, 6], (1, 2, 3))
print(nested[0][3])
print(nested[1][1])

print("Sliced :", chars[1:4])

for ch in chars:
    print("Hello", ch)
