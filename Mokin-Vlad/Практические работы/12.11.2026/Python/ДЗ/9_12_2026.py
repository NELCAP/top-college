import random

# 1
def verh(s):
    return s.upper()

def dlina(s):
    return len(s)

def palindrom(word):
    return word[::-1] == word

print(verh("привет"))
print(dlina("привет"))
print(palindrom("казак"))


# 2
def chislo(a, b):
    return random.randint(a, b)

def spisok(n):
    res = []
    for i in range(n):
        res.append(random.randint(1, 50))
    return res

def peremeshat(a):
    random.shuffle(a)
    return a

print(chislo(1, 10))
s = spisok(4)
print(s)
print(peremeshat(s))


# 3
PI = 3.14
G = 9.8
C = 300000

r = 3
print(PI * r * r)
print(10 * G)
print(C * 2)
