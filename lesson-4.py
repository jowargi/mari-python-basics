# a = []
# b = list()

# print(a)
# print(b)

# print(type(a))
# print(type(b))

# text = "Hello!"
# array = list(text)

# print(array)

# a = [1, 1.5, True, None, "Hello!", [1, 2, 3]]

# print(a)
# print(type(a))

# length = len(a)

# print(f"length: {length}")

# a = [1, 2, 3, 4, 5]

# for i in a:
#     print(i)

# a = [1, 2, 3, 4, 5]

# # 0: 1, 1: 2, 2: 3, 3: 4, 4: 5

# print(a)

# first = a[0]

# print(first)
# print(a[3])

# last = a[4]

# print(last)
# print(a[len(a) - 1])
# print(a[-1])  # len(a) - 1

# print(a[-2])  # len(a) - 2

# a = [1, 2, 3, 4, 5]

# print(a)

# del a[-1]

# print(a)

# a = [1, 2, 3, 4, 5]

# print(a)

# print(f"index: 2, value: {a[2]}")
# print(f"index: 3, value: {a[3]}")

# del a[2]

# print(a)

# print(f"index: 2, value: {a[2]}")
# print(f"index: 3, value: {a[3]}")


# a = [1, 2, 3, 4, 5]

# print(a)

# print(f"index: 3, value: {a[3]}")

# del a[4]

# print(a)

# print(f"index: 3, value: {a[3]}")

# a = [1, 2, 3, 4, 5]

# print(a)
# print(a[2])

# # 0: 1, 1: 2, 2: 3, 3: 4, 4: 5

# a[2] = 9

# print(a)
# print(a[2])

# # 0: 1, 1: 2, 2: 9, 3: 4, 4: 5

# a = [1, 2, 3, 4, 5]

# a.append(6)

# print(a)

# a = [1, 2, 3, 4, 5]
# b = [6, 7, 8]

# a.extend(b)
# a.extend([9, 10, 11])

# print(a)
# print(b)

# a = [1, 2, 3, 4, 5]

# print(a[2])

# a.insert(2, 9)

# print(a)
# print(a[2])

# a = [1, 2, 3, 2, 1]

# a.remove(2)

# print(a)

# a = [1, 2, 3, 2, 1]

# print(2 in a)  # True
# print(9 in a)  # False

# a = [1, 2, 3, 2, 1]
# target = 2

# while target in a:
#     a.remove(target)

# print(a)

# a = [1, 2, 3, 2, 1]

# print(a.count(2))  # 2
# print(a.count(3))  # 1
# print(a.count(9))  # 0

# a = [3, 2, 1, 5, 4]

# a.sort()

# print(a)

# b = ["b", "c", "a"]

# b.sort()

# print(b)

# guests = ["Shawn", "Alex", "John"]

# guests.sort()

# print(guests)

# a = [1, 4, 3, 2, 5]

# a.reverse()

# print(a)

# a = [1, 2, 3]

# a.clear()

# print(a)

# a = [1, 2, 3]
# b = a

# print(a)
# print(b)

# del b[-1]

# print(a)
# print(b)

# a = [1, 2, 3]
# b = a.copy()

# print(a)
# print(b)

# del b[-1]

# print(a)
# print(b)

a = [1, 2, 3, 2, 1]

index = a.index(2)

print(index)
print(a.index(2, index + 1))
