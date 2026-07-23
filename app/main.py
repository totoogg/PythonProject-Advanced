import logging
from concurrent.futures import ThreadPoolExecutor
import config
from app.prepare_models import prepare_posts_models, prepare_users_and_addresses
from app.save_data import post_saver, user_saver, address_saver
from fetch_data import fetch_posts,fetch_users

log = logging.getLogger(__name__)

def main():
    config.configure_logging()
    log.warning("Started")
    log.info("Fetching users and posts")

    with ThreadPoolExecutor(max_workers=10) as executor:
        future_posts_data = executor.submit(fetch_posts)
        future_users_data = executor.submit(fetch_users)
    log.info("Fetched users and posts")
    posts = prepare_posts_models(future_posts_data.result())
    users, addresses= prepare_users_and_addresses(future_users_data.result())
    log.info("Writing to database")
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(post_saver.save, posts)
        executor.map(user_saver.save, users)
        executor.map(address_saver.save, addresses)
    log.warning("Finished")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        log.warning("User interrupted")