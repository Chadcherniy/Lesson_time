# palindrome = 'A man,\nA plan,\nA canal:\nPanama.' #\n - переносит на другу строку 
# print(palindrome)



#Последовательность \t (табуляция) используется для выравнивания текста
# print('\tabc')

# print('a\tbc')

# print('ab\tc')

# print('abc\t')


'''Кроме того, вам могут понадобиться последовательности \' или \", чтобы
поместить одинарные или двойные кавычки в строку, заключенную в такие же
символы:'''
# testimony = "\"I did nothing!\" he said. \"Or that other thing.\""
# testimony
# #'"I did nothing!" he said. "Or that other thing."'
# print(testimony)
# #"I did nothing!" he said. "Or that other thing."
# fact = "The world's largest rubber duck was 54'2\" by 65'7\" by 105'"
# print(fact)
# #The world's largest rubber duck was 54'2" by 65'7" by 105'



#А если вам нужен обратный слеш, просто напечатайте два (первый из них экранирует второй):
# speech = 'The backslash (\\) bends over backwards to please you.'
# print(speech)
# #The backslash (\) bends over backwards to please you.



'''В Python вы можете объединить строки или строковые переменные с помощью
оператора +, как показано далее:'''
# 'Release the kraken! ' + 'No, wait!'
# 'Release the kraken! 'No, wait!'



'''Оператор * можно использовать для того, чтобы размножить строку. Попробуйте
ввести в интерактивный интерпретатор следующие строки и посмотрите, что получится:'''
# start = 'Na ' * 4 + '\n'
# middle = 'Hey ' * 3 + '\n'
# end = 'Goodbye.'
# print(start + start + middle + end)
# Na Na Na Na 
# Na Na Na Na 
# Hey Hey Hey 
# Goodbye.

#Strip()
# world = " earth "
# world.strip()
# 'earth'
# world.strip(' ')
# 'earth'
# world.lstrip()
# 'earth '
# world.rstrip()
# ' earth'



'''В приложении Д представлены отдельные определения групп символов, которые
можно использовать для передачи в функцию strip():'''
# import string
# string.whitespace
# ' \t\n\r\x0b\x0c'
# string.punctuation
# '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
# blurt = "What the...!!?"
# blurt.strip(string.punctuation)
# 'What the'
# prospector = "What in tarnation ...??!!"
# prospector.strip(string.whitespace + string.punctuation)
# 'What in tarnation'


# #Напишите с заглавной буквы слово, которое начинается с буквы m:
# song = """When an eel grabs your arm,
# ... And it causes great harm,
# ... That's - a moray!"""
# print(song[73::].capitalize())
# #или
# print(song.replace('moray', 'Moray'))


# #Выведите на экран все вопросы из списка, а также правильные ответы в таком
# # виде:
# # Q: вопрос
# # A: ответ
# questions = [
# "We don't serve strings around here. Are you a string?",
# "What is said on Father's Day in the forest?",
# "What makes the sound 'Sis! Boom! Bah!'?"
# ]
# answers = [
# "An exploding sheep.",
# "No, I'm a frayed knot.",
# "'Pop!' goes the weasel."
# ]
# # questions_list = '\n'.join(questions)
# # print(questions_list)
# # answer_list = '\n'.join(answers)
# # print(answer_list)
# print(f'Q: {questions[0]}')
# print(f'A: {answers[0]}')
# print(f'Q: {questions[1]}')
# print(f'A: {answers[1]}')
# print(f'Q: {questions[2]}')
# print(f'A: {answers[2]}')



# Выведите на экран следующее стихотворение, используя старый стиль форматирования. 
# Подставьте в него такие строки: 'roast beef', 'ham', 'head' и 'clam':
# poem = """My kitty cat likes %s,
#     My kitty cat likes %s,
#     My kitty cat fell on his %s
#     And now thinks he's a %s."""
# print(poem % ('roast beef', 'ham', 'head', 'clam'))



# '''
# Напишите письмо с использованием нового стиля форматирования. Сохраните
# предложенную строку в переменной letter (она понадобится вам в упражнении
# ниже):'''
# letter = """Dear {salutation} {name},
# Thank you for your letter. We are sorry that our {product}
# {verbed} in your {room}. Please note that it should never
# be used in a {room}, especially near any {animals}.
# Send us your receipt and {amount} for shipping and handling.
# We will send you another {product} that, in our tests,
# is {percent}% less likely to have {verbed}.
# Thank you for your support.
# Sincerely,
# {spokesman}
# {job_title}"""

# '''Присвойте значения переменным 'salutation', 'name', 'product', 'verbed'
# (глагол в прошедшем времени), 'room', 'animals', 'percent', 'spokesman'
# и 'job_title'. С помощью функции letter.format() выведите на экран значение переменной letter, в которую подставлены эти значения.'''
# print(letter.format(
#     salutation='Mr',
#     name='Mike',
#     product='computer',
#     verbed='crashed',
#     room='bedroom',
#     animals='pets',
#     amount='$50',
#     percent='90',
#     spokesman='Bruce Wayne',
#     job_title='Customer Service Manager'
# ))


# '''После проведения публичных опросов с целью выбора имени появились: английская подводная лодка Boaty McBoatface, 
# австралийская беговая лошадь Horsey McHorseface и шведский поезд Trainy McTrainface. 
# Используйте форматирование с символом % для того, чтобы вывести на экран победившие имена
# для утки, тыквы и шпица.'''
# #1
# print("%sy Mc%sface" % ("Duck", "Duck"))
# print("%sy Mc%sface" % ("Pumpkin", "Pumpkin"))
# print("%sy Mc%sface" % ("Spitz", "Spitz"))

# #2
# print("{}y Mc{}face".format("Duck", "Duck"))
# print("{}y Mc{}face".format("Pumpkin", "Pumpkin"))
# print("{}y Mc{}face".format("Spitz", "Spitz"))

# #3
# duck = "Duck"
# pumpkin = "Pumpkin"
# spitz = "Spitz"

# print(f"{duck}y Mc{duck}face")
# print(f"{pumpkin}y Mc{pumpkin}face")
# print(f"{spitz}y Mc{spitz}face")



