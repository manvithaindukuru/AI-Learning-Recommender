from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash

from database import add_user
from database import get_user_by_email


def register_user(name, email, password):

    existing_user = get_user_by_email(email)

    if existing_user:
        return False, "Email Already Registered"

    hashed_password = generate_password_hash(password)

    success = add_user(
        name,
        email,
        hashed_password
    )

    if success:
        return True, "User Registered"

    return False, "Registration Failed"


def login_user(email, password):

    user = get_user_by_email(email)

    if user:

        if check_password_hash(
            user["password"],
            password
        ):
            return user

    return None