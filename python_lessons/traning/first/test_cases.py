# a = input('your input: ')
# b = a.split()
# result = '_'.join(b)
# print(result)


'''Напишите программу, которая определяет, бьёт ли одна карта другую.
Если встречаются две карты одной масти, то побеждает та, у которой выше значение;
Если карты разных мастей, то карта, имеющая козырную масть, побеждает;
Если карты разных мастей и нет козырных, то никто не побеждает.'''

# durak_deck = 36
# mast = ['C', 'D', 'H', 'S'] #clubs, diamonds, hearts, or spades
# value_list = ['6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'] #6 through 10, jack, queen, king, or ace

# def check_card():
#     input_cards = input().split()
#     trump = input().strip().upper()  # на случай, если введут 's' вместо 'S'

#     card1_str = input_cards[0].upper()
#     card2_str = input_cards[1].upper()

#     def parse_card(card_str):
#         suit = card_str[-1]
#         value = card_str[:-1]
#         return value, suit

#     value1, suit1 = parse_card(card1_str)
#     value2, suit2 = parse_card(card2_str)

#     # Проверка: масти одинаковые?
#     if suit1 == suit2:
#         # Сравниваем по значению
#         idx1 = value_list.index(value1)
#         idx2 = value_list.index(value2)
#         if idx1 > idx2:
#             print('First')
#         else:
#             print('Second')
#     else:
#         # Масти разные → смотрим козыря
#         if suit1 == trump and suit2 != trump:
#             print('First')
#         elif suit2 == trump and suit1 != trump:
#             print('Second')
#         else:
#             print('Error')

# check_card()


'''Напишите программу, которая принимает на вход список целых чисел и 
выводит на экран значения, которые повторяются в нём более одного раза.

Для решения задачи может пригодиться метод sort списка.

Формат ввода:
Одна строка с целыми числами, разделёнными пробелом.

Формат вывода:
Строка, содержащая числа, разделённые пробелом. Числа не должны повторяться, порядок вывода может быть произвольным.'''


# def proga(num_str: str):
#     # Преобразуем в целые числа!
#     numbers = list(map(int, num_str.split()))
    
#     # Находим повторяющиеся значения
#     seen = set()
#     duplicates = set()
    
#     for num in numbers:
#         if num in seen:
#             duplicates.add(num)
#         else:
#             seen.add(num)
    
#     # Преобразуем в список, сортируем, выводим
#     result = sorted(duplicates)
#     print(' '.join(map(str, result)))

# proga(input())


'''Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.'''
# from typing import List

# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         # Словарь для хранения {значение: индекс}
#         num_map = {}
        
#         for i, num in enumerate(nums):
#             complement = target - num  # дополнение до цели
            
#             # Если дополнение уже есть в словаре — пара найдена
#             if complement in num_map:
#                 return [num_map[complement], i]
            
#             # Сохраняем текущее число и его индекс
#             num_map[num] = i
        
#         # Эта строка никогда не выполнится (по условию задачи всегда есть решение)
#         return []

'''Given an integer x, return true if x is a palindrome, and false otherwise.'''
# class Solution:
#     def isPalindrome(self, x: int) -> bool:
#         s = str(x)
#         reversed_s = s[::-1]
#         if s == reversed_s:
#             return True
#         else:
#             return False

# test = Solution().isPalindrome(123321)
# print(test)


'''Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.'''

'''For example, 2 is written as II in Roman numeral, just two ones added together. 12 is written as XII, which is simply X + II. The number 27 is written as XXVII, which is XX + V + II.

Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not IIII. Instead, the number four is written as IV. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as IX. There are six instances where subtraction is used:

I can be placed before V (5) and X (10) to make 4 and 9. 
X can be placed before L (50) and C (100) to make 40 and 90. 
C can be placed before D (500) and M (1000) to make 400 and 900.
Given a roman numeral, convert it to an integer.'''

Symbol = ['I', 'V', 'X', 'L', 'C', 'D', 'M']
Value = [1, 5, 10, 50, 100, 500, 1000]

# Создаём словарь
my_dict = {}
for roman, arab in zip(Symbol, Value):
    my_dict[roman] = arab

# Получаем ввод
s = input('Введите римские цифры: ').upper()
s_split = list(s)    
total = 0
prev_value = 0

# Идём СПРАВА НАЛЕВО (проще) или СЛЕВА НАПРАВО (тоже можно)
# Вариант: справа налево
for char in reversed(s):
    #создаем переменную со значение подходящим под введенное римское число
    value = my_dict[char]
    # если число меньше - вычитаем
    if value < prev_value:
        total -= value
    # если число больше - прибавляем
    else:
        total += value
    prev_value = value

print(total)



        
