# 1
d1 = {"apple": 3, "pear": 5}
print(d1)

# 2
d2 = {"a": 10, "b": 20}
s = 0
for v in d2.values():
    s += v
print(s)

# 3
d3 = {"apple": 3, "pear": 5}
k = input("Введите ключ: ")
if k in d3:
    print("есть")
else:
    print("нет")

# 4
a = {"a": 1, "b": 2}
b = {"b": 3, "c": 4}
a.update(b)
print(a)

# 5
d5 = {"a": 10, "b": 25, "c": 7}
max_k = ""
max_v = 0
for k in d5:
    if d5[k] > max_v:
        max_v = d5[k]
        max_k = k
print(max_k)
