from datetime import datetime
from typing import Optional

import msgspec
from pydantic import Field, StringConstraints
from typing_extensions import Annotated

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.constraints import NAME_REGEX
from anbor_types.identity.user.dto import AuthorInfoShortDTO

CURRENCY_NAME_MAX_LENGTH = 100
CURRENCY_SHORT_NAME_MAX_LENGTH = 10
CURRENCY_FRACTIONAL_UNIT_MAX_LENGTH = 100
CURRENCY_BID_MAX = 32767  # SmallInteger column

type ATCurrencyName = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=CURRENCY_NAME_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
]
type ATCurrencyShortName = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=CURRENCY_SHORT_NAME_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
]
type ATCurrencyFractionalUnit = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=CURRENCY_FRACTIONAL_UNIT_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
]
type ATCurrencyBid = Annotated[int, Field(ge=1, le=CURRENCY_BID_MAX)]


# Full-state PUT: code and country stay as the template set them.
class CurrencyUpdateDTO(BasePydanticModel):
    name: ATCurrencyName
    short_name: ATCurrencyShortName
    fractional_unit: ATCurrencyFractionalUnit
    bid: ATCurrencyBid


class CurrencyListDTO(msgspec.Struct):
    id: ID_T
    name: str
    short_name: str
    code_symbol: str
    code: int
    bid: int
    flag: str
    fractional_unit: str
    created_at: datetime
    updated_at: datetime
    created_by: Optional[AuthorInfoShortDTO] = None
    updated_by: Optional[AuthorInfoShortDTO] = None


class CurrencyShortListDTO(msgspec.Struct):
    id: ID_T
    name: str
    code_symbol: str


class CurrencyShortDTO(msgspec.Struct):
    id: ID_T
    code_symbol: str


class CurrencyCodeSymbolDTO(msgspec.Struct):
    code_symbol: str


class CurrencyDetailedInternalDTO(msgspec.Struct):
    id: ID_T
    code_symbol: str
    bid: int


class CurrencyTemplateDTO(msgspec.Struct):
    """A global currency a company may add; it is copied, never edited."""

    id: ID_T
    name: str
    short_name: str
    code_symbol: str
    code: int
    fractional_unit: str
    flag: str
