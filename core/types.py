from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from typing import TypedDict

class ResponseType(TypedDict):
    date: str
    value: dict[str,Decimal]

@dataclass(frozen=True)
class CurrencyValue:
    currency: str
    value: Decimal

@dataclass(frozen=True)
class CurrencyInfo:
    data: date
    currency: str
    value: list[CurrencyValue]

    @classmethod
    def from_currency_info_response(cls,
                                    info: ResponseType,
    source_currency: str,
                                    target_currency: set[str],
    ) -> 'CurrencyInfo':
        return cls(
            date = date.fromisoformat(info["date"]),
            currency=source_currency,
            value=[
                CurrencyValue(currency=name, value=value)
                for name, value in info["value"].items()
                if name in target_currency
            ]
        )