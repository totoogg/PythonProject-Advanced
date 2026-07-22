import datetime
import random
from pathlib import Path
from typing import Any
from unittest import mock

import pytest
from _pytest.fixtures import SubRequest
from aiohttp.test_utils import TestClient
from aresponses import ResponsesMockServer

from app import create_app
from core.config import TARGET_CURRENCIES, configure_logging
from tests.fixtures import urls

configure_logging()

@pytest.fixture
def loop(event_loop):
    return event_loop

@pytest.fixture
async def aresponses(loop) -> ResponsesMockServer:
    async with ResponsesMockServer(loop=loop) as server:
        server.add_local_passthrough()
        yield server

@pytest.fixture
async def client(aiohttp_client) -> TestClient:
    return await aiohttp_client(create_app())

@pytest.fixture
def mock_currencies_list_response(
        aresponses: ResponsesMockServer,

) -> dict[str, str]:
    return urls.mock_list_currencies(aresponses)

@pytest.fixture
def mock_currency_api_response(
        request: SubRequest,
        aresponses: ResponsesMockServer,
) -> tuple[str, dict[str, Any]]:
    date_str: str = datetime.date.today().isoformat()
    param = request.param
    if isinstance(param, str):
        currency = param
    else:
        currency, date_str = param

    currency = currency.lower()
    currency_data = {
        cur: random.random()
        for cur in TARGET_CURRENCIES
    }
    currency_data[currency] = 1
    prepared_response = {
        "date": date_str,
        currency: currency_data,
    }

    urls. mock_currencies_api(aresponses, prepared_response)
    return currency, prepared_response

@pytest.fixture
def mock_cache_dir_config(tmp_path: Path) -> Path:
    with mock.patch(
        "core.currency_rates_getter.CACHE_DIR",
        tmp_path
    ):
        yield tmp_path