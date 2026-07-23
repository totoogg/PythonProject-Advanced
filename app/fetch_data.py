import logging
from typing import Any
import requests
import config

log = logging.getLogger(__name__)

def fetch_api(url: str) -> list[dict[str, Any]]:
    return requests.get(url).json()

def fetch_users() -> list[dict[str, Any]]:
    log.info("Fetching users")
    data = fetch_api(config.USERS_API)
    log.info("Fetched users: %s", data)
    return data

def fetch_posts() -> list[dict[str, Any]]:
    log.info("Fetching posts")
    data = fetch_api(config.POSTS_API)
    log.info("Fetched posts: %s", data)
    return data
