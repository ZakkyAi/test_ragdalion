import requests

url = 'http://iot.trial.ragdalion.com:1880/iot-interview/api'

headers = {
    'Content-Type': 'application/json'
}

response = requests.get(url, headers=headers)


print(response.json())