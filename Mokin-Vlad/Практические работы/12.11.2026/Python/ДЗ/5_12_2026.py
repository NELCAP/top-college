# 1
def f1():
    print("“Don't compare yourself with anyone in this world...")
    print("if you do so, you are insulting yourself.”")
    print("\t\t\t\t\tBill Gates")

f1()

# 2
def f2(a, b):
    for i in range(a + 1, b):
        if i % 2 == 0:
            print(i, end=' ')
    print()

f2(4, 15)

# 3
def f3(n, s, fill):
    for i in range(n):
        if fill:
            print(s * n)
        elif i == 0 or i == n - 1:
            print(s * n)
        else:
            print(s + ' ' * (n - 2) + s)

f3(4, '#', True)
f3(5, '*', False)

# 4
def f4(a, b, c, d, e):
    m = a
    for x in [b, c, d, e]:
        if x < m:
            m = x
    return m

print(f4(12, 5, 34, 2, 9))

# 5
def f5(a, b):
    if a > b:
        a, b = b, a
    p = 1
    for i in range(a, b + 1):
        p *= i
    return p

print(f5(5, 2))

# 6
def f6(n):
    s = str(n)
    return len(s)

print(f6(3456))

# 7
def f7(n):
    s = str(n)
    if s == s[::-1]:
        return True
    else:
        return False

print(f7(123321))
print(f7(421987))
