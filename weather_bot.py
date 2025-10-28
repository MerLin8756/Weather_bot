import requests, datetime, telebot, time

TOKEN = ""   # Токен бота

weather = {
    'thunderstorm with light rain': "Гроза с небольшим дождем",
    'thunderstorm with rain': "Гроза с дождем",
    'thunderstorm with heavy rain': "Гроза с сильным дождем",
     'light thunderstorm': "Легкая гроза",
     'thunderstorm': "Гроза",
     'drizzle': "Морось",

'light rain': "Моросящий дождь",
'heavy intensity rain': "Сильный дождь",
'shower rain': "Ливневый дождь",
'mist': "Дымка",
'haze': "Дымка",
'fog': "Туман",
'clear sky': "Ясное небо",
'few clouds': "Небольшая облачность",
'scattered clouds': "Рассеянная облачность",
'broken clouds': "Разорванная облачность",
'overcast clouds': "Пасмурная облачность",
}

bot = telebot.TeleBot(TOKEN)# Создание объекта бота

city = ''

user = ''

current_chat_id = None

@bot.message_handler(func=lambda message: True, commands=['menu'])

def Help(message):
    bot.send_message(message.chat.id,f'Здравствуйте, {message.from_user.username}, \nвы обратились за помощью к WeatherReport,\nчтобы узнать текущее состояние погоды в вашем городе, пожалуйста, наберите\n на клавиатуре команду:\n [/place (Здесь укажите название города)]')

@bot.message_handler(func=lambda message: True, commands=['place'])

def current_place(message):
    global city, user, current_chat_id
    city = message.text.replace('/place', '').strip()
    user = message.from_user.username
    current_chat_id = message.chat.id
    start()

def start():
  try:
    global city, user, current_chat_id
    url = '' # создайте ЮРЛ с API ключом
    weather_data = requests.get(url).json() # отправка запроса

    humidity = weather_data['main']['humidity']

    temperature = round(weather_data['main']['temp']) # получение данных


    desсription = ((weather_data['weather'][0]['description'])) # получение данных



    feeling_temperature = round(weather_data['main']['feels_like'])  # получение данных
    full_description = f' Состояние погоды:\n {weather[desсription]} \n\n Текущая погода: {temperature-273}°С \n\n Ощущается как: {feeling_temperature-273}°С \n Уровень влажности:{humidity}%\n\n Атмосферное давление:\n\n {round((weather_data['main']['pressure'])* 0.75006,2)} мм рт. ст.'
    current_time = datetime.datetime.now().hour



    if (current_time > 6) and (current_time <= 12):
        bot.send_message(current_chat_id,'Доброе утро!' + "\n\n" + full_description + "\n\n" + f'Спасибо, что обратились, всегда рад помочь,{user}')

    elif (current_time>12) and (current_time<=18):
          bot.send_message(current_chat_id,'Добрый День!'+"\n\n"+full_description + "\n\n" + f'Спасибо, что обратились, всегда рад помочь, {user}')

    elif (current_time>18) and ((current_time)<=24):
          bot.send_message(current_chat_id,'Добрый вечер!'+"\n\n"+full_description + "\n\n" + f'Спасибо, что обратились, всегда рад помочь, {user}')

    elif (current_time>24) and ((current_time)<=6):
          bot.send_message(current_chat_id,'Доброй ночи!'+"\n\n"+full_description + "\n\n" + f'Спасибо, что обратились, всегда рад помочь, {user}')
    else:
        None

  except Exception as e:
    bot.send_message(current_chat_id,f'Простите,{user}, не могу вам помочь,  возможно город указан не правильно')

bot.polling(none_stop =True)
