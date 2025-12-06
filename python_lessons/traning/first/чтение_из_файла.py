
# Открываем файл для чтения
# with open("python_lessons/lesson_file/txt1.txt", 'r') as file:
#     content = file.read()
#     # print(content)
    
# Открываем файл для записи
# with open("new_txt1.txt", 'w') as file1:
#     file1.write('Привет, новый файл!\n')
#     file1.write('Я изучаю пайтон')
    
# Читаем файл
# print('Читайем файл построчно')

# # Читаем файл построчно
# with open("python_lessons/lesson_file/txt2.txt", 'r') as file:
#     for line in file:
#         print(line.strip()) #Если оставить оп умолчанию, то метод strip уберет пробелы в тексте
        
# # Добавляем данные в существующий файл
# with open('new_txt1.txt', 'a') as file2:
#     file2.write('\n Эта строка добавлена в конец файла')
    
# with open('new_txt1.txt', 'r') as file3:
#     content = file3.read()
#     print(content)

'''Напишите программу, которая считывает содержимое файла, 
подсчитывает количество строк, слов и символов, 
а затем записывает результат в новый файл.'''


with open('new_txt1.txt') as file3:
    lines = file3.readlines()  # читаем все строки в список
    
    # Шаг 2: подсчитать всё
    count_lines = len(lines)
    count_simbols = sum(len(line) for line in lines)  # включая символы новой строки
    count_words = sum(len(line.split()) for line in lines)
    
# (Опционально) вывести на экран
print(f"Строк: {count_lines}")
print(f"Слов: {count_words}")
print(f"Символов: {count_simbols}")
