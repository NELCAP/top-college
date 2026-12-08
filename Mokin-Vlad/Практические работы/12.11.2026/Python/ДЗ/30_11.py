# Задание 1
x = int(input("x = "))
y = int(input("y = "))
res = 1
for i in range(y):
    res = res * x
print(res)

# Задание 2
k = 0
for i in range(100, 999):
    a = i // 100
    b = i // 10 % 10
    c = i % 10
    if a == b or b == c or a == c:
        k += 1
print(k)

# Задание 3
k = 0
for i in range(100, 9999):
    if i < 1000:
        a = i // 100
        b = i // 10 % 10
        c = i % 10
        if a != b and b != c and a != c:
            k += 1
    if i >= 1000:
        a = i // 1000
        b = i // 100 % 10
        c = i // 10 % 10
        d = i % 10
        if a != b and a != c and a != d and b != c and b != d and c != d:
            k += 1
print(k)

# Задание 4
num = input("Введите число: ")
new_num = ""
for i in num:
    if i != "3" and i != "6":
        new_num = new_num + i
print(new_num)
