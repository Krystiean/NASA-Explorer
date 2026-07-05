import os
import re
import requests


def clean_filename(title):
    title = re.sub(r'[<>:"/\\|?*]', "", title)
    title = title.replace(" ", "_")
    return title


def download_image(url, title):
    os.makedirs("images", exist_ok=True)

    safe_title = clean_filename(title)
    path = os.path.join("images", safe_title + ".jpg")

    response = requests.get(url)

    if response.status_code != 200:
        print("Nie udało się pobrać zdjęcia.")
        return None

    with open(path, "wb") as file:
        file.write(response.content)

    return path