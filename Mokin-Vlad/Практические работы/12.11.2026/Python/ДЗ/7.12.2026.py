# 1
def citata():
    print('''"Don't let the noise of others' opinions
drown out your own inner voice."
                        Steve Jobs''')

citata()

# 2
def nechet(a, b):
    for i in range(a + 1, b):
        if i % 2 != 0:
            print(i)

nechet(1, 10)

# 4
def maksimum(a, b, c, d):
    m = a
    if b > m:
        m = b
    if c > m:
        m = c
    if d > m:
        m = d
    return m

print(maksimum(3, 9, 2, 7))

# 5
def summa_range(a, b):
    s = 0
    for i in range(a, b + 1):
        s = s + i
    return s

print(summa_range(1, 5))

# 7
def schastlivoe(n):
    s = str(n)
    sum1 = int(s[0]) + int(s[1]) + int(s[2])
    sum2 = int(s[3]) + int(s[4]) + int(s[5])
    if sum1 == sum2:
        return True
    else:
        return False

print(schastlivoe(123420))
