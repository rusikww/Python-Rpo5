# # Основы алгоритмизации и программирования
# print('Hello World !')

# # Типы данных

# name = 'Ruslan';
# age = 18
# height = 185.5;
# is_stdent = True

# print(type(name))
# print(type(age))
# print(type(height))
# print(type(is_student))


# # Арефметика

# a = int(input('a: '))
# b = int(input('b: '))
# # b = 3
# print(a + b) 
# print(a - b) 
# print(a * b) 
# print(a / b) 

# print(a // b) # Целочисленное деление  
# print(a % b) # Остаток от деления
# print(a ** b) # Возведение в степень
# # переобразование типов - int(), float(), srt()

# # условноеконструкции - ветвления if elif else
# # Операторы сравнения : > , < , >= , <= , ==, !=
# логические операторы: and, or, not
# age = int(input('Введите возраст'))
# if age >= 18:
#     print('Соверщеннолетний')
# elif >= 0:
#     print('Несоверщеннолетний')
# else:
#     print('Вам не может быть меньше нулю')

score = int(input("Введите ваши баллы: "))

if score >= 90:
    print("отлично")
elif score >= 70:
    print("хорошо")
elif score >= 50:
    print("удовлетворительно")
else:
    print("неудовлетворительно")

age = 20
if age >= 18 and age <= 30:
    print('Возраст от 18 до 30')

day = input('Введите день недели: ')
if day == "Суббота" or day == "Воскресенье":
    print("Выходнойы")

is_student = False
if not is_student:
    print('Не студент')



# задние 2
# задание 2
num = 20

if num >= 23:
    print('Студент')
elif num >= 16:
    print('школьник')
elif num >= 7:
    print('дошкольник')
else:
    print('молодой')