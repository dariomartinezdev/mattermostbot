import uuid
import time

mfa_store = {}

def generate_code(user_id, target_email):

    code = str(uuid.uuid4())[:6]

    mfa_store[user_id] = {
        "code": code,
        "target": target_email,
        "expires": time.time() + 300
    }

    return code


def validate_code(user_id, code):

    if user_id not in mfa_store:
        return False, None

    data = mfa_store[user_id]

    if time.time() > data["expires"]:
        del mfa_store[user_id]
        return False, None

    if data["code"] != code:
        return False, None

    target = data["target"]

    del mfa_store[user_id]

    return True, target
