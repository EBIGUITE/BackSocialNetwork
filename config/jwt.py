from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from models.user_model import User  # adapt this import

def protected(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        # Check JWT validity
        verify_jwt_in_request()
        user_id = get_jwt_identity()

        # Check user existence
        tokenUser = User.getUserById(user_id)
        if not tokenUser:
            return jsonify({"message": "unauthorized!"}), 401

        # Pass the tokenUser to the route handler
        return fn(tokenUser, *args, **kwargs)

    return wrapper
