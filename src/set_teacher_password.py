"""Add or update a teacher credential in teachers.json."""

import getpass
import json
import sys

from auth import TEACHERS_FILE, hash_password


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python set_teacher_password.py USERNAME")

    username = sys.argv[1]
    password = getpass.getpass("New teacher password: ")
    if not password:
        raise SystemExit("Password must not be empty")

    salt, password_hash = hash_password(password)
    if TEACHERS_FILE.exists():
        data = json.loads(TEACHERS_FILE.read_text(encoding="utf-8"))
    else:
        data = {"teachers": []}
    teachers = data["teachers"]
    teacher = next(
        (entry for entry in teachers if entry["username"] == username), None
    )
    if teacher is None:
        teacher = {"username": username}
        teachers.append(teacher)
    teacher["salt"] = salt
    teacher["password_hash"] = password_hash
    TEACHERS_FILE.write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Credentials saved for {username}")


if __name__ == "__main__":
    main()
