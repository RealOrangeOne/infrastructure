#!/usr/bin/env python3

import getpass
import hashlib
import json
import sys
import time
import tomllib
from pathlib import Path
from secrets import compare_digest, token_urlsafe

CREDENTIALS_FILE = Path(__file__).parent / "credentials.toml"
ROOT = Path("/srv")


def get_credentials():
    if not CREDENTIALS_FILE.is_file():
        print("Missing credentials", CREDENTIALS_FILE, file=sys.stderr)
        return {}

    data = tomllib.loads(CREDENTIALS_FILE.read_text())

    credentials = {}

    for user in data.get("user", []):
        credentials[user["username"]] = user

    return credentials


def check_password(username: str, candidate: str) -> Path | None:
    if len(candidate) >= 100 or len(username) >= 100:
        return None

    credentials = get_credentials()

    if (user := credentials.get(username)) is None:
        return None

    for password in user["passwords"]:
        salt, _, hashed_password = password.partition("$")

        if compare_digest(hashed_password, hash_password(candidate, salt)):
            return (ROOT / user.get("root", user["username"])).resolve()

    return None


def get_backend(data=None):
    i = data or json.load(sys.stdin)

    if not (dir := check_password(i["user"], i["pass"])):
        print("Invalid credentials", file=sys.stderr)
        exit(1)

    if not dir.is_dir() or not dir.is_relative_to(ROOT):
        print("Invalid directory", dir, file=sys.stderr)
        exit(1)

    o = {
        "type": "local",
        "_root": str(dir),
    }
    if data:
        return data
    else:
        json.dump(o, sys.stdout)


def hash_password(password, salt):
    return hashlib.scrypt(
        password.encode(),
        salt=salt.encode(),
        n=2**17,
        r=8,
        p=1,
        maxmem=256 * 1024 * 1024,
        dklen=32,
    ).hex()


def generate():
    password = getpass.getpass()

    start = time.perf_counter()
    salt = token_urlsafe(16)
    hash = hash_password(password, salt)
    duration = time.perf_counter() - start

    print(f"{salt}${hash}")
    print(f"Duration: {duration:.3f}s")


def main():
    try:
        argv = sys.argv[1]
    except IndexError:
        argv = ""

    match argv:
        case "generate":
            generate()
        case "test":
            username = input("Username: ")
            password = getpass.getpass()

            start = time.perf_counter()
            is_valid = bool(get_backend({"user": username, "password": password}))
            duration = time.perf_counter() - start

            print(f"{is_valid} in {duration:.3f}s")
        case _:
            get_backend()


if __name__ == "__main__":
    main()
