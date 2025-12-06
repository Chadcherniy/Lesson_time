# def numbs(guess: int):

#     if guess < 7:
#         print('too low')
#     elif guess > 7:
#         print('too high')
#     else:
#         print('just right')
# numbs(5)

# #Проверка на соответствие условиям фрукта  
# def fruits(small: bool, green: bool) -> str:

#     if small and green:
#         print('Горошек')
#     elif small and not green:
#         print('Вишня')
#     elif not small and green:
#         print('Арбуз')
#     elif not small and not green:
#         print('Тыква')
# fruits(True, True) 
    
# #Проверка возраста
# #Инициализировали функцию в которую передаем параметр "age" с типом int.
# def person(age: int):

#     if age < 13:
#         print('Child')
#     elif 13 <= age < 18:
#         print('teenager')
#     elif 18 <= age <= 65:
#         print('Adult')
#     else:
#         print('Oldman')

# age_input = int(input('Введите возраст: '))
# result = person(age_input)

# def num_is_chet() -> None:
#     num = input('Введите число: ')
#     try:
#         num = int(num)
#         if num % 2 == 0:
#             print('Chetnoe')
#         else:
#             print('NeChetnoe')
#     except ValueError:
#         print('Ошибка: введите целое число!')

# # Вызов:
# num_is_chet()  # Запросит ввод у пользователя

#Проверка числа на положительное, 0 или отрицательное
def znak_of_num():
    num = input('Введите число: ')
    try:
        num = int(num)
        if num == 0:
            print(f'{num} is 0')
        elif num > 0:
            print(f'{num} is positive')
        else:
            print(f'{num} is negative')
    except ValueError:
        print('Ошибка: введите целое число!')

# Вызов:
znak_of_num()  # Запросит ввод у пользователя