n = int(input("Количество чисел: "))
numbers = []
even = 0

for i in range(n):
    x = int(input("Введите число: "))
    numbers.append(x)

    if x % 2 == 0:
        even += 1

print("Список:", numbers)
print("Сумма:", sum(numbers))
print("Среднее:", sum(numbers) / n)
print("Максимум:", max(numbers))
print("Минимум:", min(numbers))
print("Чётных чисел:", even)
