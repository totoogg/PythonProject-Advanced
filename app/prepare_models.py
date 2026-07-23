import logging
from typing import Any
from app.models import Post, User, UserAddress

log = logging.getLogger(__name__)

def prepare_posts_models(posts_data: list[dict[str, Any]]) -> list[Post]:
    log.info("Preparing posts models")
    posts = [Post(id=post["id"], user_id=post["userId"],
                  title=post["title"], body=post["body"]) for post in posts_data]
    log.info("Prepared posts: %s", posts)
    return posts

def prepare_users_and_addresses(users_data: list[dict[str, Any]]) -> typle[list[User], list[UserAddress]]:
    log.info("Preparing users and addresses models")
    user: list[User] = []
    address: list[UserAddress] = []

    for user in users_data:
        user.append(
            User(
                id=user["id"],
                name=user["name"],
                email=user["email"],
                username=user["username"],
            )
        )
        address = user["address"]
        address.append(
            UserAddress(
                user_id=user["id"],
                street=address["street"],
                city=address["city"],
                suite=address["suite"],
                zipcode=address["zipcode"],
            )
        )
    log.info("Prepared users: %s", user)
    log.info("Prepared addresses: %s", address)
    return user, address