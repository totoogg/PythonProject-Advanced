import json
from datetime import date
from decimal import Decimal

def json_ecode_default(obj):
    if isinstance(obj, date):
        return obj.isoformat()
    if isinstance(obj, Decimal):
        return str(obj)
    raise TypeError(f"Type {type(obj)} not serializable")

json_encoders = json.JSONEncoder(
    ensure_ascii=False,
    indent=2,
    default=json_ecode_default
)

json_decoders = json.JSONDecoder(
    parse_float=Decimal,
    parse_int=Decimal,
)