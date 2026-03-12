import requests

TOKEN = '8687085475:AAG0JFrqmIUFIajQHe4BuhJFk1tNO9RWbFo'
url = (f'https://api.telegram.org/bot{TOKEN}/getUpdates')
user_id = {'chat_id': '505766869'}

response=requests.get(url, user_id)
print(response.json())