# # base.py
# from playsound import playsound
# import os

# # Полный путь к файлу
# file_path = r"C:\Users\user\OneDrive\Рабочий стол\python\sound\alfa-boegolovka.mp3"
# типы данных; int, float, str, bool, list, tuple, dict, set
# числа 24 и 3.14 являются примерами типов int и float соответственно
# текст "Hello, World!" является примером типа str 
# логическое значение True является примером типа bool
# список [1, 2, 3] является примером типа list
# кортеж (1, 2, 3) является примером типа tuple
# словарь {"key": "value"} является примером типа dict

#print("Hello, World!")
# name = input("Enter Name ")
# print("Hello,", name)
# d = [12,34,6,'hello', 55]
# b = list('hello')
# print(d[0])
# # d[start:stop+1:step]
# print(d[0:3]) # срез списка
# print(len(d)) # длина списка  

# методы списка
# d.append(1000) # добавить элемент в конец списка
#d.insert(1, 344) # добавить элемент по индексу
#d.extend([7,8,9]) # расширить список другим списком and d.extend(b)
# d.remove(6) # удалить элемент по значению
# d.pop() # удалить последний элемент и вернуть его
#d.clear() # очистить список
#print(d.count(34)) # количество вхождений элемента
# print(d.index('hello')) # индекс элемента
#d.reverse() # разворот списка
# d.sort() # сортировка списка
# b.sort()
# print(b)
# d_copy = d.copy() # копирование списка
# print(d_copy)


                            #очередь, первый пришол первый ушол FIFO (first in first out) append, pop(0)
                            #стек, последний пришол первый ушол LIFO (last in first out) append, pop()
#логичные операторы < > <= >= == != and or not



# q = int(input("Введите ваше число "))
# w = input("Введите ваш знак ")
# y = int(input("Введите ваше второе число "))

# if w=="-":
#     print(q - y)
# elif w=="+":
#     print(q + y)
# elif w=="*":
#     print(q * y)
# elif w=='/':
#     if y==0:
#         print("Что ты наделал ")
#         playsound(file_path)
#     else:
#         print(q / y)
# elif w=="**":
#     print(q ** y)
# elif w=="//":
#     print(q // y)
# elif w=="%":
#     print(q % y)
# else:
#     print("Мне не известен этот знак")


N = int(input("N: "))
K = int(input("K: "))

people = list(range(1, N + 1))
order = []
i = 0

while people:
    i = (i + K - 1) % len(people)
    order.append(people.pop(i))

print(order)
