#Простой цикл вывода и увеличения значения переменной пока выполняется условие
# count = 1
# while count <= 5:
#     print(count)
#     count += 1
    
    
    
# # Цикл работает пока не будет введено "q"
# while True:
#     stuff = input("String to capitalize [type q to quit]: ")
#     if stuff == "q":
#         break
#     print(stuff.capitalize())



'''прочитаем целое число, и если оно
четное, выведем на экран его значение в квадрате, если же нечетное — пропустим
его. Мы даже добавим несколько комментариев. И вновь для выхода из цикла используем строку q:'''
# while True:
#     value = input("Integer, please [q to quit]: ")
#     if value == 'q': # выход
#         break
#     number = int(value)
#     if number % 2 == 0: # нечетное число
#         continue
#     print(number, "squared is", number*number)
    
    
    
'''Если цикл while завершился нормально (без вызова break), управление передается
в опциональный блок else. Вы пользуетесь этим, когда кодируете цикл так, чтобы,
выполняя некоторую проверку, он прервался, как только проверка успешно выполнится. Блок else запустится в том случае, если цикл while пройдет полностью, но
искомый объект так и не будет найден:'''
# numbers = [1, 3, 5, 6, 12]
# position = 0
# while position < len(numbers):
#     number = numbers[position]
#     if number % 2 == 0:
#         print('Found even number', number)
#         break
#     position += 1
# else: # break не вызываем
#     print('No even number found')



# #Вполне возможно пройти по строке таким образом:
# word = 'thud'
# offset = 0
# while offset < len(word):
#     print(word[offset])
#     offset += 1

# #Однако существует более характерный для Python способ решения этой задачи:
# word = 'thud'
# for letter in word:
#     print(letter)

# # Пробегается по элементам пока не найдет "х"
# word = 'thudxiix'
# for letter in word:
#     if letter == 'x':
#         print("Eek! An 'x'!")
#         break
#     print(letter)
# else:
#     print("No 'x' in there.")
    
    

# # Используйте цикл for, чтобы вывести на экран значения списка [3, 2, 1, 0]  
# my_list = [3, 2, 1, 0]
# for el in my_list:
#     print(el)
    

# '''Присвойте значение 7 переменной guess_me и значение 1 переменной number.
# Напишите цикл while, который сравнивает переменные number и guess_me.
# Выведите строку 'too low', если значение переменной start меньше значения переменной guess_me. Если значение переменной number равно значению
# переменной guess_me, выведите строку 'found it!' и выйдите из цикла. Если
# значение переменной number больше значения переменной guess_me, выведите
# строку 'oops' и выйдите из цикла. Увеличьте значение переменной number на
# выходе из цикла.'''
# guess_me = 7
# number = 1
# while number <= guess_me:  # или while True, но с аккуратным управлением
#     if number < guess_me:
#         print('too low')
#         number += 1  # увеличиваем только здесь
#     elif number == guess_me:
#         print('found it')
#         break
#     else:   # number > guess_me
#         print('oops')

    
# '''Присвойте значение 5 переменной guess_me. Используйте цикл for для того,
# чтобы проитерировать с помощью переменной number по диапазону range(10).
# Если значение переменной number меньше, чем значение guess_me, выведите
# на экран сообщение 'too low'. Если оно равно значению guess_me — выведите
# сообщение 'found it!', а затем выйдите из цикла. Если значение переменной
# number больше, чем guess_me, выведите на экран сообщение 'oops' и выйдите
# из цикла.'''
# guess_me_2 = 5
# for numb in range(10):
#     if numb < guess_me_2:
#         print('too low')
#     elif numb == guess_me_2:
#         print('found it!')
#         break
#     else:   # number > guess_me_2
#         print('oops')
#         break


'''1. Обратный отсчёт (уровень: 🟢 легко)
Напишите программу, которая считает от 10 до 0 и выводит каждое число. В конце напечатайте "Blast off!".'''
# numb_max = 10
# numb_min = 0
# while numb_max >= numb_min:
#     print(numb_max)
#     numb_max -= 1
# else:
#     print('Blast off!')
    
# #ИЛИ так
# count = 10
# while count > 0:
#     print(count)
#     count -= 1
# print('Blast off!')


'''2. Угадай число (уровень: 🟡 средний)
Создайте игру:

Загадайте число (например, secret = 7).
Пусть пользователь вводит числа в цикле while, пока не угадает.
Если число меньше — напишите "too low",
если больше — "too high",
если угадал — "You got it!" и выход из цикла.
💡 Используйте input() и int(). '''

# secret = 7

# while True:
#     numb = input('Введите число: ')
    
#     if int(numb) < secret:
#         print('too low')
#     elif int(numb) > secret:
#         print('too high')
#     else:
#         print('You got it!')
#         break


'''3. Сумма вводимых чисел (уровень: 🟡 средний)
Пользователь вводит числа по одному.
Цикл продолжается, пока он не введёт 0.
Выведите сумму всех введённых чисел (кроме самого 0).'''

total = 0  # сумма

while True:
    numb = input('Введите число: ')
    guess = int(numb)
    
    if guess == 0:
        break
    total += guess

print(total)