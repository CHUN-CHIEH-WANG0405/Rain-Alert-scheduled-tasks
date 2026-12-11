import requests
import os
from datetime import *
from vonage import Auth, Vonage
from vonage_sms import SmsMessage, SmsResponse

vonage_api_key = os.getenv("VONAGE_API_KEY")
vonage_api_secret = os.getenv("VONAGE_API_SECRET")

account_sid = os.getenv("ACCOUNT_SID")
auth_token = os.getenv("AUTH_TOKEN")
api_secret = os.getenv("API_SECRET")
twilio_api_key = os.getenv("TWILIO_API_KEY")

api_key = "cef79f8af41a2ba4a37c044a76ee3f20"

weather_params = {
    "lat": 24.7812815,
    "lon": 121.013621,
    "appid": api_key,
    "cnt": 4,
}

response = requests.get(url = "https://api.openweathermap.org/data/2.5/forecast", params = weather_params)
response.raise_for_status()
print(f'Status code: {response.status_code}')
weather_data = response.json()
print(weather_data)
# print(weather_data['list'][0]['weather'][0]['id'])

id_list = []
datetime_list = []
times = 0
will_rain = False

for item in weather_data["list"]:
    dt = item['dt_txt']
    utc_obj = datetime.strptime(dt, "%Y-%m-%d %H:%M:%S")
    tw_obj = utc_obj + timedelta(hours = 8)
    tw_str = tw_obj.strftime("%Y-%m-%d %H:%M")
    datetime_list.append(tw_str)

    weather_id = item["weather"][0]["id"]
    id_list.append(weather_id)


for i in id_list:
    if i < 700:
        will_rain = True

if will_rain:
    # client = Client(twilio_api_key, api_secret, account_sid)
    # message = client.messages.create(
    #     body = "It's going to rain today. Remember to bring an ☂",
    #     from_ = "+17372508034",
    #     to = "+886905073557"
    # )
    #
    # print(message.status)

    client = Vonage(
        Auth(
            api_key = vonage_api_key,
            api_secret = vonage_api_secret
        )
    )

    message = SmsMessage(
        to = "886905073557",
        from_ = "Vonage APIs",
        text = "It's going to rain today. Remember to bring an ☂",
    )

    response : SmsResponse = client.sms.send(message)
    print(response)
