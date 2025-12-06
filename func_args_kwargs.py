'''9.1. Определите функцию good(), которая возвращает следующий список:
['Harry', 'Ron', 'Hermione'].'''

# def good():
#     potter = ['Harry', 'Ron', 'Hermione']
#     return potter

'''9.2. Определите функцию генератора get_odds(), которая возвращает нечетные
числа из диапазона range(10). Используйте цикл for, чтобы найти и вывести
третье возвращенное значение.'''

# # Мое решение, с лишней логикой, и функция не работает как сказано в задании
# def get_odds(first=0, last=10, step=1):
#     number = first
#     while number < last:
#         yield number
#         number += step
        
# nambers = []
# numb = get_odds(0,11)
# for x in numb:
#     if x % 2 == 0:
#         continue
#     else:
#         nambers.append(x)
# print(nambers[2])

'''9.3. Определите декоратор test, который выводит строку 'start' при вызове функции и строку 'end', когда функция завершает свою работу.'''
# def test(func):
#     def wrapper(*args, **kwargs):
#         print('start')
#         result = func(*args, **kwargs)
#         print('end')
#         return result
#     return wrapper

'''✅ Правильное решение:'''
# @test
# def get_odds():
#     for number in range(10):
#         if number % 2 == 1:
#             yield number

# # Найдём третье нечётное число
# count = 0
# for odd in get_odds():
#     count += 1
#     if count == 3:
#         print(odd)
#         break
    
'''9.4. Определите исключение OopsException. Сгенерируйте его и посмотрите, что
произойдет. Затем напишите код, позволяющий поймать это исключение и вывести строку 'Caught an oops'.'''

# class OopsException(Exception):
#     pass

# def check():
#     my_list = []
#     try:
#         for i in range (10):
#             my_list.append(i)
#             raise OopsException('Panic')
#     except OopsException:
#         print('Caught an oops')
    
