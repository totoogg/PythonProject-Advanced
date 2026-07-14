import logging
from exceptions import RequestError

log = logging.getLogger(__name__)

def run_example(func):
    log.info("Running example")
    try:
        data = func(
            "https://example.org/weather", headers={"spam": "eggs"}
        )
    except RequestError:
        log.exception("Request error")
    else:
        log.info("Request successful: %s", data)