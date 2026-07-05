import requests
from config import API_KEY, BASE_URL


def get_nasa_data(date=None):
    params = {
        "api_key": API_KEY
    }

    if date:
        params["date"] = date

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        print(response.text)
        return None

    return response.json()