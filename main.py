import requests
from datetime import *
from vonage import Auth, Vonage
from vonage_sms import SmsMessage, SmsResponse

account_sid = "AC1cdc90c1b2a4a25be66d9d7cacf51266"
auth_token = "feb062dbabae1782c860919c55c9efd6"
api_secret = "L9kf2H2YJP40CrGRewX5Kfmx3mCbjxeW"
curapi_key = "SKde313d6734609cf4f469c82bc27d1b01"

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
    # client = Client(curapi_key, api_secret, account_sid)
    # message = client.messages.create(
    #     body = "It's going to rain today. Remember to bring an ☂",
    #     from_ = "+17372508034",
    #     to = "+886905073557"
    # )
    #
    # print(message.status)

    client = Vonage(
        Auth(
            api_key = "6d40d6e2",
            api_secret = "9J(!ls*a$hq30*65m$"
        )
    )

    message = SmsMessage(
        to = "886905073557",
        from_ = "Vonage APIs",
        text = "It's going to rain today. Remember to bring an ☂",
    )

    response : SmsResponse = client.sms.send(message)
    print(response)
