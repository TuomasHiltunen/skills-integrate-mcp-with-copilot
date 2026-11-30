"""Teacher credential verification using passwords stored as PBKDF2 hashes."""

import hashlib
import hmac
import json
import secrets
from pathlib import Path

TEACHERS_FILE = Path(__file__).with_name("teachers.json")
PBKDF2_ITERATIONS = 600_000


class TeacherCredentialsNotConfiguredError(RuntimeError):
    """Raised when no local teacher credentials file has been provisioned."""


def hash_password(password: str) -> tuple[str, str]:
    salt = secrets.token_bytes(16)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    return salt.hex(), password_hash.hex()


def verify_teacher(username: str, password: str) -> bool:
    if not TEACHERS_FILE.exists():
        raise TeacherCredentialsNotConfiguredError(
            "Teacher credentials are not configured; run "
            "'python src/set_teacher_password.py USERNAME' to add a teacher."
        )

    data = json.loads(TEACHERS_FILE.read_text(encoding="utf-8"))
    for teacher in data["teachers"]:
        if teacher["username"] == username:
            salt = bytes.fromhex(teacher["salt"])
            expected_hash = bytes.fromhex(teacher["password_hash"])
            actual_hash = hashlib.pbkdf2_hmac(
                "sha256", password.encode("utf-8"), salt, PBKDF2_ITERATIONS
            )
            return hmac.compare_digest(actual_hash, expected_hash)
    return False
