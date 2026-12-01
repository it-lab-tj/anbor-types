from datetime import datetime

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
