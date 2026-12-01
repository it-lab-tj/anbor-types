from datetime import datetime
from typing import Optional

import msgspec

from anbor_types import ID_T
from anbor_types.identity.user.dto import AuthorInfoShortDTO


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
