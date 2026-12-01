# Задание 1
student = {
    "name": "Влад",
    "age": 17,
    "group": "ИС-11"
}
print("Имя:", student["name"])
print("Возраст:", student["age"])
print("Группа:", student["group"])

print()

# Задание 2
product = {
    "name": "Тетрадь",
    "price": 40
}
product["price"] = 55
product["count"] = 3
print(product)

print()

# Задание 3
words = {
    "cat": "кот",
    "dog": "собака",
    "book": "книга"
}
print(words.get("book"))
print(words.get("sun", "Перевод не найден"))

print()

# Задание 4
backpack = {
    "тетрадь": 3,
    "ручка": 2,
    "яблоко": 1
}
del backpack["яблоко"]
print("яблоко" in backpack)
print(len(backpack))

print()

# Задание 5
prices = {
    "хлеб": 50,
    "молоко": 90,
    "сыр": 150
}
for product, price in prices.items():
    print(product, "-", price, "руб.")
