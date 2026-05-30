import requests

name = input('Введите свой имя: ')

while True:
    message = input('Введите сообщение: ')
    name_result = requests.get('http://127.0.0.1:5000/messanger', params={'name': name, 'text': message})
    
# a = requests.get('https://www.google.com/search', params={'q':"3ома88ав@"})
# print(a.text)

