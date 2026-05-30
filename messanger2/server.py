from flask import Flask, request
import time
from random import *

app = Flask(__name__)

message_list = []

@app.route('/messanger')
def messanger():
    global message
    name = request.args.get('name')
    time1 = time.time()
    text = request.args.get('text')
    message = {'name':name, 'time':time1, 'text':text}
    # with open('message_history.txt', 'a+') as f:
    #     f.write(message)
    message_list.append(message)


@app.route('/messages')
def messages_server():
    last_time = float(request.args.get('last_time', 0))
    need_to_sent = []
    for time1 in message_list:
        if time1['time'] > last_time:
            need_to_sent.append(time1)
    return {"messages":need_to_sent}



# break_tag = "<br>"
app.run()
