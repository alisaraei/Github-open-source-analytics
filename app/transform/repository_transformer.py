
def transform_repository(data):
    repository = {
        "repo_id": data["id"],
        "owner": data["owner"]["login"],
        "name": data["name"],
        "description": data["description"],
        "language": data["language"],
        "license": data["license"]["spdx_id"] if data["license"] else None,
        "size": data["size"],
        "created_at": data["created_at"],
        "updated_at": data["updated_at"],
        "default_branch": data["default_branch"],
        "html_url": data["html_url"]
    }
    return repository

def transform_repository_metrics(data):
    metrics = {
        "repo_id": data["id"],
        "stars": data["stargazers_count"],
        "forks": data["forks_count"],
        "watchers": data["watchers_count"],
        "open_issues": data["open_issues"],
    }
    return metrics