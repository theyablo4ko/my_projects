import requests
import time
import datetime

last_time = 0

while True:
    result = requests.get(f'http://127.0.0.1:5000/messages?last_time={last_time}').json()
    for message in result.get('messages'):
        last_time = message.get("time")
        print()
        print(f'Отправил: {message.get("name")}')
        print(f'Сообщение: {message.get("text")}')
        print(f'Время отправки: {datetime.datetime.fromtimestamp(message.get("time")).strftime("%H:%M:%S")}')
        print()
    time.sleep(1)



# print(result.get('messages'))
