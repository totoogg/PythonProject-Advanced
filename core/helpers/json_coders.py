import json
from datetime import date
from decimal import Decimal
from typing import Any


def json_encoder_default(obj: Any) -> str:
    if isinstance(obj, date):
        return obj.isoformat()
    if isinstance(obj, Decimal):
        return str(obj)
    raise TypeError("Type not serializable")

json_encoder = json.JSONEncoder(default=json_encoder_default, ensure_ascii=False,  indent=2)
json_decoder_decimal = json.JSONDecoder(parse_float=Decimal, parse_int=Decimal)