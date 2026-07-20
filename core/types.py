from dataclasses import dataclass
from datetime import date
from decimal import Decimal

ResponseType = dict[str, str| dict[str, Decimal]]

@dataclass(frozen=True)
class CurrencyValue:
    currency: str
    value: Decimal

@dataclass(frozen=True)
class CurrencyInfo:
    currency: str
    date: date
    value: list[CurrencyValue]

    @classmethod
    def from_currency_info_response(cls
                                    ,info: ResponseType,
                                    source_currency: str,
                                    target_currency: set[str]) -> 'CurrencyInfo':
        return cls(
            date=date.fromisoformat(info["date"]),
            currency=source_currency,
            value=[CurrencyValue(currency=name, value=value)
                   for name, value in info[source_currency].items()
                   if name in target_currency],

        )
