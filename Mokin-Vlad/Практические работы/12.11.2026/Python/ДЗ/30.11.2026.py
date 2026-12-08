# Задание 1
def find_min_index(spisok):
    min_el = spisok[0]
    min_i = 0
    for i in range(len(spisok)):
        if spisok[i] < min_el:
            min_el = spisok[i]
            min_i = i
    return min_i

nums = [12, 5, 8, 2, 19, 3]
print(find_min_index(nums))


# Задание 2
def sort_numbers(text):
    parts = text.split()
    numbers = []
    for x in parts:
        numbers.append(int(x))
    
    numbers.sort()
    
    res = ""
    for n in numbers:
        res = res + str(n) + " "
    return res

s = "15 3 42 8 1 20"
print(sort_numbers(s))
