# Приветствие

# name = input('Как вас зовут? ')
# age = input('Сколько вам лет? ')

# try: 
#     age = int(age)
#     print(f"Привет, {name}! Тебе {age} лет, и через 5 лет тебе будет {age + 5}")

# except ValueError as e: print(f"Возраст должен быть числом!")


# Обмен валют

# amount = input("Введите сумму в долларах: ")

# try:
#     amount = float(amount)
#     print(f"Ваши {amount} долларов, делают {amount * 0.92:.2f} евро")

# except ValueError as e:
#     print("Сумма должна быть числом!")

# Четность

# number = input("Введите число, я проверю его на четность: ")
# try:
#     number = int(number)
#     if number % 2 == 0:
#         print(f"Число {number} является четным")
#     else: print(f"Число {number} является нечетным")
# except ValueError as e:
#     print("Введите число!")

# Манипуляции со списком

# fruits = ['яблоко', 'банан', 'груша', 'киви', 'ананас']
# print(fruits[1])
# fruits[2] = 'шоколадка'
# fruits.append("кофе")
# for fruit in fruits:
#     print(fruit)
    

# Проверка пароля

# secret_password = "python123"
# input_pass = input("Введите пароль: ")
# if secret_password == input_pass.strip:
#     print("Доступ разрешен!")
# else: print("Не правильный пароль!")


# таблица умножения

# for i in range(1, 11):
#     print(f"5 x {i} = {5*i}")

# сумматор 

# total = 0
# while True:
#         number = input("Введите число для сумматора: ")
#         try:
#             number = int(number)
#         except ValueError as e:
#             print("Введите число!")
#             continue
#         if number == 0:
#             print(f"Сумма всех чисел {total}")
#             break
#         else:
#             total += number

# Максимум из трех

# def find_max(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else: return c

# print(find_max(10,6,15))

# Словари

# students = {
#     "Алекс": 5,
#     "Мария": 4,
#     "Иван": 3,
# }
# for key, value in students.items():
#     print(f"Студент {key} получил {value}")

# Магия срезов

# def reverse_string(text):
#     return text[::-1]

# print(reverse_string("Hello world!"))