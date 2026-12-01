from datetime import datetime
from typing import List, Optional

import msgspec

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.enums import StatusEnum
from anbor_types.handbook.annotated import ATRegionName


class RegionShortDTO(msgspec.Struct):
    id: ID_T
    name: str


class RegionCreateDTO(BasePydanticModel):
    name: ATRegionName
    # None is top level.
    parent_id: Optional[ID_T] = None


class RegionUpdateDTO(RegionCreateDTO): ...


class RegionListDTO(msgspec.Struct):
    id: ID_T
    name: str
    parent: Optional[RegionShortDTO]
    status: StatusEnum
    created_at: datetime


class RegionDetailedDTO(RegionListDTO):
    # One level only; deeper levels are fetched by id.
    children: List[RegionShortDTO]
