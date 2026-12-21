import json
import os
from pathlib import Path
import shlex
import sys
import tempfile


def save(path, data):
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8") as file:
        json.dump(data, file, allow_nan=False)
    os.replace(file.name, path)


def run(folder, command):
    path = folder / STATE
    backup = folder / (STATE + ".backup")
    if command == "restore":
        data = json.loads(backup.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("invalid backup")
        save(path, data)
        return data
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    if command == "backup":
        save(backup, data)
        return "backup saved"
    if command == "show":
        return data
    args = shlex.split(command)
    if not args:
        raise ValueError("missing command")
    output = handle(data, *args)
    save(path, data)
    return output


STATE = "open-api-client.json"
HELP = "save NAME /path | preview NAME | get NAME"

import http.client
import re


def handle(data, action, name, *args):
    routes = data.setdefault("routes", {})
    if action == "save" and len(args)==1 and re.fullmatch(r"/[a-zA-Z0-9_/-]+",args[0]):
        routes[name] = args[0]
        return name
    if action == "preview":
        return "GET "+routes[name]
    if action == "get":
        client = http.client.HTTPConnection("127.0.0.1",8765,timeout=3)
        try:
            client.request("GET",routes[name])
            response = client.getresponse()
            result = [response.status,json.loads(response.read(65536))]
            data["last"] = result
            return result
        except http.client.HTTPException as error:
            raise ValueError("request failed") from error
        finally:
            client.close()
    raise ValueError("invalid action")


if __name__ == "__main__":
    print(HELP)
    print("show | backup | restore | quit")
    for line in sys.stdin:
        if line.strip() == "quit":
            break
        try:
            print(json.dumps(run(Path.cwd(), line.strip()), ensure_ascii=True))
        except (ValueError, KeyError, TypeError, OSError, IndexError, OverflowError) as error:
            print("Check input or local data:", type(error).__name__)
