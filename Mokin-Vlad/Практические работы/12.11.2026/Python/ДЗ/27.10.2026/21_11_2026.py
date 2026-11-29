# 1
text = input("Введите строку: ")
clean_text = text.replace(" ", "").lower()

if clean_text == clean_text[::-1]:
    print("Это палиндром")
else:
    print("Это не палиндром")


# 2
user_text = input("Введите текст: ")
words = input("Введите слова через пробел: ").split()

for w in words:
    user_text = user_text.replace(w, w.upper())

print(user_text)


# 3
some_text = "Привет! Как твои дела? У меня всё отлично. Пишу код на Python."
count = some_text.count(".") + some_text.count("!") + some_text.count("?")

print("Количество предложений:", count)
