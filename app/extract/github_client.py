import os
import requests
from dotenv import load_dotenv
load_dotenv()
token = os.getenv("TOKEN")



headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

response = requests.get("https://api.github.com/user", headers=headers)

def get_repository(owner, repo):
    url = f"https://api.github.com/repos/{owner}/{repo}"
    try:
        result = requests.get(url, headers=headers)

        if result.status_code == 200:
            return result.json()
        elif result.status_code == 404:
            print(f"Repository {owner}/{repo}not found")
            return None
        elif result.status_code == 401:
            print(f"Repository {owner}/{repo} authentication failed")
            return None
        elif result.status_code == 403:
            print(f"Repository {owner}/{repo} permission denied")
            return None
        else:
            print(f"Repository {owner}/{repo} failed")
            return None
    except requests.exceptions.RequestException as err:
        print(f"failed to connect API: {err}")
        return None