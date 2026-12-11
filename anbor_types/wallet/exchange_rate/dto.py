from datetime import datetime
from decimal import Decimal
from typing import Optional

import msgspec

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.annotated import ATRate
from anbor_types.wallet.currency.dto import CurrencyShortDTO


class ExchangeRateShortDTO(msgspec.Struct):
    id: ID_T
    rate: Decimal
    target_currency: CurrencyShortDTO


class ExchangeRateCreateDTO(BasePydanticModel):
    target_currency_id: ID_T
    rate: ATRate


class ExchangeRateUpdateDTO(BasePydanticModel):
    rate: ATRate


class ExchangeRateDTO(msgspec.Struct):
    id: ID_T
    target_currency: CurrencyShortDTO
    rate: Decimal
    bid: int
    created_at: datetime
    created_by_id: Optional[ID_T]
