from urllib.parse import urlparse
from core.config import (
    CURRENCIES_LIST_API_URL,
    CURRENCY_API_URL,
)

def extract_host_and_path(url:str) -> tuple[str, str]:
    parsed = urlparse(url)
    return (
        parsed.hostname,
        parsed.path,
    )

if __name__ == "__main__":
    print(extract_host_and_path(CURRENCIES_LIST_API_URL))
    print(extract_host_and_path(CURRENCY_API_URL))