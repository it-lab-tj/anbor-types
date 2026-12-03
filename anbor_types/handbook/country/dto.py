from datetime import datetime
from typing import Optional

import msgspec

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.enums import StatusEnum


class CountryCreateDTO(BasePydanticModel):
    # A global (default) country; companies pick, they do not define.
    country_id: ID_T


class CountryDTO(msgspec.Struct):
    id: ID_T
    country_id: ID_T
    name: str
    flag: str
    status: StatusEnum
    created_at: datetime


class DefaultCountryDTO(msgspec.Struct):
    # Global catalog row; `dial_code` and `phone_body_length` drive phone input.
    id: ID_T
    name: str
    flag: str
    dial_code: Optional[str]
    phone_body_length: Optional[int]
