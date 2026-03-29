import bcrypt

def hash_password(password: str):

    byte_pwd = password.encode('utf-8')

    salt = bcrypt.gensalt()

    hash_pwd = bcrypt.hashpw(byte_pwd, salt)

    return hash_pwd.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str):
    return bcrypt.checkpw(
        plain_password.encode('utf-8'), 
        hashed_password.encode('utf-8')
    )