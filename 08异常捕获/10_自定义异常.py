# exceptions.py
class UserRegistrationError(Exception):
    """用户注册相关错误的基类"""
    pass

class InvalidUsernameError(UserRegistrationError):
    def __init__(self, username: str):
        self.username = username
        super().__init__(f"Username '{username}' is invalid. Must be 3-20 alphanumeric chars.")

class EmailAlreadyExistsError(UserRegistrationError):
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Email '{email}' is already registered.")


#from exceptions import InvalidUsernameError, EmailAlreadyExistsError


def register_user(username: str, email: str):
    if not (3 <= len(username) <= 20 and username.isalnum()):
        raise InvalidUsernameError(username)

    if email in ["admin@example.com", "test@example.com"]:  # 模拟已存在
        raise EmailAlreadyExistsError(email)

    print(f"User {username} registered successfully!")


# 使用
try:
    register_user("ab123", "admin@example.com")
except InvalidUsernameError as e:
    print(f"❌ 注册失败: {e}")
except EmailAlreadyExistsError as e:
    print(f"📧 邮箱已存在: {e.email}")