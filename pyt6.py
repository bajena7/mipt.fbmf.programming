numbers = list(map(int, input("Введите числа: ").split()))
checked = []

for x in numbers:
    if x not in checked:
        print(x, "встречается", numbers.count(x), "раз")
        checked.append(x)
