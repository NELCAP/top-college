# Задание 1
def show_quote():
    print("“Don't compare yourself with anyone in this world…")
    print("if you do so, you are insulting yourself.”")
    print("                                        Bill Gates")

show_quote()
print("-" * 30)


# Задание 2
def show_even(a, b):
    if a > b:
        a, b = b, a
    for i in range(a + 1, b):
        if i % 2 == 0:
            print(i, end=" ")
    print()

show_even(2, 15)
print("-" * 30)


# Задание 3
def draw_square(size, symbol, is_full):
    for i in range(size):
        if is_full or i == 0 or i == size - 1:
            print((symbol + " ") * size)
        else:
            print(symbol + " " * (size * 2 - 3) + symbol)

draw_square(5, "*", True)
print()
draw_square(5, "*", False)
print("-" * 30)


# Задание 4
def get_min(a, b, c, d, e):
    m = a
    if b < m:
        m = b
    if c < m:
        m = c
    if d < m:
        m = d
    if e < m:
        m = e
    return m

print("Минимум:", get_min(10, 4, 23, 2, 15))
print("-" * 30)


# Задание 5
def mult_range(start, end):
    if start > end:
        start, end = end, start
    res = 1
    for i in range(start, end + 1):
        res = res * i
    return res

print("Произведение:", mult_range(5, 2))
print("-" * 30)


# Задание 6
def count_digits(num):
    s = str(abs(num))
    return len(s)

print("Цифр в числе:", count_digits(3456))
print("-" * 30)


# Задание 7
def is_palindrome(num):
    s = str(num)
    if s == s[::-1]:
        return True
    else:
        return False

print("123321 палиндром:", is_palindrome(123321))
print("421987 палиндром:", is_palindrome(421987))
