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
    result = requests.get(f"https://api.github.com/repos/{owner}/{repo}", headers=headers)
    return result.json()