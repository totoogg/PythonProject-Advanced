__all__ = ('app',)

import logging
from aiohttp import web
from core.currency_rates_getter import CurrencyRatesGetter
from helpers.request_param_reader import get_currency_and_date_from_request

log = logging.getLogger(__name__)

routes = web.RouteTableDef()

@routes.get('/rates/{currency}')
@routes.get('/rates/{currency}/{date}')
async def get_currency_rates(request: web.Request) -> web.Response:
    currency, selected_date = await get_currency_and_date_from_request(request)
    log.info("Fetching rates for %s", currency)
    getter = CurrencyRatesGetter(currency = currency, for_date=selected_date)
    info_bytes = await getter.get_currency_info()
    log.info("Got info: %s", info_bytes)
    return web.json_response(info_bytes)

def create_app() -> web.Application:
    app = web.Application()
    app.add_routes(routes)
    return app

app = create_app()