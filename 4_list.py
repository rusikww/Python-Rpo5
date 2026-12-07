# List -Списки
# data = ["Victor", 28, 185.5, True]

# students = ["Андрей", "Миран", "Руслан", "Марк", "Артем"]
# print(students)
# # обращение по индексу
# print(students[0])
# print(students[-1])
# print(students[len(students) - 1])

# # срезы списка
# print(students[1:4])
# print(students[:4])
# print(students[1:])
# print(students[::-1])

# # изменение элементов
# numbers = [1, 2, 3]
# numbers[0] = 10
# print(numbers)

# #основные методы списков
# numbers.append(4)
# print(numbers)
# numbers.insert(0, 0)
# print(numbers)
# numbers.remove(10)
# print(numbers)
# numbers.pop(0)
# print(numbers)
# numbers.sort()
# print(numbers)
# numbers.sort(reverse=True)
# print(numbers)
# numbers.reverse()
# print(numbers)
# numbers.clear()
# print(numbers)

# #функции для списков
# print(len(numbers))
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))

# print(5 in numbers)
# print(100 in numbers)

# #цикл + список
# students

# # генератор списка
# nums = []
# for i in range(1, 6):
#     nums.append(i)
#     print(nums)

# # короткий вариант генератора
# numbers = [i for i in range(1, 11)]
# print(numbers)

# # короткий вариант генератора с условием 
# numbers = [i for i in range(1, 21) if i % 2 == 0]
# print(numbers)


# numbers = []
# for i in range(1, 21):
#     if i % 2 == 0:
#         numbers.append(i)
# print(numbers)



# Задание 1
grades = [5, 4, 3, 5, 4, 5, 3]
print("длина списка", len(grades))
print(sum(grades) / len(grades))
print(max(grades))
print(min(grades))

# Задание 2
students = ["Андрей", "Миран", "Руслан"]
students.append("Марк")
students.append("Артем")
students.remove("Руслан")

for i in students:
    print(i)

# Задание 3
index = 0
numbers =  [1, 2, 3, 5, 6, 7, 8]
num = int(input("Введите число "))
# print(type(num))
if num in numbers:
     print("Найденно ", numbers.index(num))
else:
    print("Нету ")

