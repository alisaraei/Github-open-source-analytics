import os
import requests


token = os.getenv('TOKEN')
headers = {"Authorization": f"token {token}"}


def get_repository(owner:str,repo:str):
    url = f"https://api.github.com/repos/{owner}/{repo}"
    response = requests.get(url , headers=headers)
    data = response.json()
    return data
