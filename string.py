# print(word[2:6])
# print(word[:3])
# print(word[3:])
# print(word[:])

# word[0] = "j" # так нельзя - ошибка
word = "Jython"
print(word)

#методы для строк
text = "Hello world"
print(text.upper()) #верхний регистр
print(text.lower()) #нижний регистр
print(text.capitalize()) # первая буква заглавная
print(text.replace("Puthon", "World !")) # заменить первое на второе
print(text.count("o")) # посчитатть сколько раз встречаеться в строке 
print(text.find("ll")) # найти индекс где встречаеться
text = " Hello Python"
print(text.strip()) # убрать пробеллы по краям

answer = input("Введите да или нет ")
if answer.lower() == "да":
    print("Вы согласились")

print(len(answer))

# экранированные последовательности
print("Hello\nworld !") # новая строка
print("Hello\tworld !") # табуляция
print("Hello\"world !") # кавычки
print("Hello\\world !") # обратный слэш


# Задания 

text = input("предложение: ")
print(text.strip())
print(text.lower()) 

print("кол-во букв ", print(text.count("а")))
print(text.replace(" ", "_"))
print(text)