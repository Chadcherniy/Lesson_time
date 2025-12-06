from collections import Counter
from collections import defaultdict
# s = 'abracadabra'
# items = ["яблоко", "банан", "яблоко", "апельсин", "банан", "киви"]

# letters_count = Counter(s) # -> Counter({'a': 5, 'b': 2, 'r': 2, 'c': 1, 'd': 1})
# print(letters_count)
# words_count = Counter(items)
# print(words_count)

# r = Counter()
# for i in [1,1,1,2,2,3,3,3,3]:
#     r[i] += 1
# print(r)


df = defaultdict(int)
df['count'] = 4
print(df) 

cities = [
    ('Alex', 'Moscow'),
    ('Sergey', 'Tula'),
    ('Masha', 'Vitebsk'),
    ('Sergey', 'Moscow'),
    ('Sergey', 'Tula'),
    ('Masha', 'Ufa'),
    ('Alex', 'Vitebsk'),
    ('Sergey', 'Moscow'),
    ('Alex', 'Moscow'),
]
# начальное значение будет множество
persons = defaultdict(set)
# идет перебор ключей и значений для составления словаря
for k, v in cities:
    persons[k].add(v)

print(persons)
# -> defaultdict(<class 'set'>, {'Alex': {'Vitebsk', 'Moscow'}, 'Sergey': {'Moscow', 'Tula'}, 'Masha': {'Vitebsk', 'Ufa'}})