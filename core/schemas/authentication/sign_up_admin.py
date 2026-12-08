from ninja import Schema


class SignUpAdminIn(Schema):
    email: str
    name: str
    password: str
