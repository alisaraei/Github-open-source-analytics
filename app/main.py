from extract.github_client import get_repository

owner = input()
repo = input()

result = get_repository(owner , repo)
print(result["owner"]["repo"])
