''' 8.1. Создайте англо-французский словарь с названием e2f и выведите его на экран.
Вот ваши первые слова: dog/chien, cat/chat и walrus/morse.'''

e2f = {
    'dog': 'chien',
    'cat': 'chat',
    'walrus': 'morse'
}

'''8.2. Используя словарь e2f, выведите французский вариант слова walrus.'''

# print(e2f['walrus'])

'''8.3. Создайте французско-английский словарь f2e на основе словаря e2f.
Используйте метод items.'''

f2e = {}
for en_word, f_word in e2f.items():
    f2e[f_word] = en_word

# print(f2e)

# Или, ещё короче, с использованием генератора словаря:
# f2e = {f_word: en_word for en_word, f_word in e2f.items()}
# print(f2e)

'''8.4. Используя словарь f2e, выведите английский вариант слова chien.'''
# print(f2e['chien'])

'''8.5. Выведите на экран множество английских слов из ключей словаря e2f.'''
# print(set(e2f))

'''8.6. Создайте многоуровневый словарь life. Используйте следующие строки для
ключей верхнего уровня: 'animals', 'plants' и 'other'. Сделайте так, чтобы
ключ 'animals' ссылался на другой словарь, имеющий ключи 'cats', 'octopi'
и 'emus'. Сделайте так, чтобы ключ 'cats' ссылался на список строк со значениями 'Henri', 'Grumpy' и 'Lucy'. 
Остальные ключи должны ссылаться на пустые словари.'''

# cats = ['Henri', 'Grumpy', 'Lucy']
# animals = {'cats': cats, 'octopi': {}, 'emus': {}}

# life = {
#     'animals': animals,
#     'plants': {},
#     'other': {}
# }

'''8.7. Выведите на экран высокоуровневые ключи словаря life.'''
# print(life.keys())

'''8.8. Выведите на экран ключи life['animals'].'''
# print(life['animals'].keys())

'''8.9. Выведите значения life['animals']['cats'].'''
# for value in life['animals']['cats']:
#     print(value)
    
'''8.10. Используйте генератор словаря, чтобы создать словарь squares. Используйте
range(10), чтобы получить ключи. В качестве значений используйте возведенное в квадрат значение каждого ключа.'''
# squares = {key: key*key for key in range(10)}
# print(squares)

'''8.11. Используйте генератор множества, чтобы создать множество odd из нечетных
чисел диапазона range(10).'''

# odd = set()
# for numb in range(10):
#     if numb % 2 == 0:
#         continue
#     else:
#         odd.add(numb)
# print(odd)

'''8.12. Используйте включение генератора, чтобы вернуть строку 'Got ' и числа из
диапазона range(10). Итерируйте по этой конструкции с помощью цикла for.'''

# # Неправильно, потому что не использовано включение генератора. Но по смыслу правильно
# for numb in range(10):
#     print(f'Got {numb}')
    
# # Правильно
# for item in (f'Got {numb}' for numb in range(10)):
#     print(item)

'''8.13. Используйте функцию zip(), чтобы создать словарь из кортежа ключей
('optimist', 'pessimist', 'troll') и кортежа значений ('The glass is half full',
'The glass is half empty', 'How did you get a glass?').'''

# my_dict = {}
# kluchi = ('optimist', 'pessimist', 'troll')
# znachenia = ('The glass is half full', 'The glass is half empty', 'How did you get a glass?')
# for key, value in zip(kluchi, znachenia):
#     my_dict[key] = value
# print(my_dict)

'''8.14. Используйте функцию zip(), чтобы создать словарь с именем movies, в котором
объединены списки titles = ['Creature of Habit', 'Crewel Fate', 'Sharks On
a Plane'] и plots = ['A nun turns into a monster', 'A haunted yarn shop', 'Check
your exits'].'''

movies = {}
titles = ['Creature of Habit', 'Crewel Fate', 'Sharks On a Plane']
plots = ['A nun turns into a monster', 'A haunted yarn shop', 'Check your exits']
for key, value in zip(titles, plots):
    movies[key] = value
print(movies)