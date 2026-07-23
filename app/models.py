from dataclasses import dataclass

@dataclass(frozen=True)
class User:
    id: int
    username: str
    email: str
    name: str

@dataclass(frozen=True)
class UserAddress:
    user_id: int
    street: str
    suite: str
    city: str
    zipcode: str

@dataclass(frozen=True)
class Post:
    id: int
    title: str
    user_id: int
    body: str