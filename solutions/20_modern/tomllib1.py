import tomllib


def dependencies(path):
    with open(path, "rb") as file:
        data = tomllib.load(file)
    return data.get("project", {}).get("dependencies", [])
