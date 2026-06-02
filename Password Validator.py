def validate_password(password):
    errors = []
    special_chars = "!@#$%^&*"

    if len(password) < 8:
        errors.append("At least 8 characters required")

    if not any(ch.isupper() for ch in password):
        errors.append("At least one uppercase letter required")

    if not any(ch.islower() for ch in password):
        errors.append("At least one lowercase letter required")

    if not any(ch.isdigit() for ch in password):
        errors.append("At least one digit required")

    if not any(ch in special_chars for ch in password):
        errors.append("At least one special character required")

    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }

print(validate_password("weak"))
print(validate_password("Weak123"))
print(validate_password("MySecure@1"))