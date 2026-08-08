from extract.github_client import get_repository
from transform.repository_transformer import transform_repository_metrics , transform_repository

owner = input()
repo = input()

data = get_repository(owner , repo)
repository = transform_repository(data)
repository_metrics = transform_repository_metrics(data)

print(repository)
print(repository_metrics)
