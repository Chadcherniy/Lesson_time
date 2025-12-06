
#создании контекстных менеджеров с использованием классов
class ContextManager(): 
    def __init__(self): 
        print('init method called') 
          
    def __enter__(self): 
        print('enter method called') 
        return self
      
    def __exit__(self, exc_type, exc_value, exc_traceback): 
        print('exit method called') 
  
  
with ContextManager() as manager: 
    print('with statement block') 

'''В этом случае создается объект ContextManager. Он присваивается переменной, 
следующей за ключевым словом as (manager в данном случае).  
При запуске вышеуказанной программы последовательно выполняются следующие действия:

__init__()
__enter__()
инструкции (код внутри блока with)
__exit__() [параметры этого метода используются для управления исключениями]'''


'''Давайте используем вышеприведенную концепцию для создания класса, который применяется для управлении файловыми ресурсами. 
Класс FileManager помогает открыть файл, записать/прочитать содержимое, а затем закрыть его.'''
class FileManager(): 
    def __init__(self, filename, mode): 
        self.filename = filename 
        self.mode = mode 
        self.file = None
          
    def __enter__(self): 
        self.file = open(self.filename, self.mode) 
        return self.file
      
    def __exit__(self, exc_type, exc_value, exc_traceback): 
        self.file.close() 
  
# загрузка файла
with FileManager('test.txt', 'w') as f: 
    f.write('Test one more') 
  
print(f.closed) 

'''Управление подключением к базе данных с помощью контекстного менеджера
Давайте создадим простую систему управления подключениями к базе данных. 
Количество подключений к базе данных, которые могут быть открыты одновременно, также ограничено (как и файловые дескрипторы). 
Поэтому контекстные менеджеры полезны при управлении соединениями с базой данных, так как есть вероятность, что программист может забыть закрыть соединение.'''

from pymongo import MongoClient 
  
class MongoDBConnectionManager(): 
    def __init__(self, hostname, port): 
        self.hostname = hostname 
        self.port = port 
        self.connection = None
  
    def __enter__(self): 
        self.connection = MongoClient(self.hostname, self.port) 
        return self
  
    def __exit__(self, exc_type, exc_value, exc_traceback): 
        self.connection.close() 
  
# подключение к localhost
with MongoDBConnectionManager('localhost', '27017') as mongo: 
    collection = mongo.connection.SampleDb.test 
    data = collection.find({'_id': 1}) 
    print(data.get('name')) 