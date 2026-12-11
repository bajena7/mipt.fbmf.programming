import random

number = random.randint(1, 100)
attempts = 0

while True: 
    x = int(input("Угадай число: "))
    attempts += 1

    if x < number:
        print("Загаданное число больше")
    elif x > number:
        print("Загаданное число меньше")
    else:
        print("Угадано!")
        print("Количество попыток:", attempts)
        break
