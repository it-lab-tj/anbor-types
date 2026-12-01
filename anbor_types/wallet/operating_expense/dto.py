from datetime import datetime
from typing import Optional

import msgspec

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.annotated import ATComment
from anbor_types.common.enums import StatusEnum
from anbor_types.handbook.annotated import ATOperatingExpenseTitle
from anbor_types.handbook.enums import OperatingExpenseTypeEnum


class OperatingExpenseShortListDTO(msgspec.Struct):
    id: ID_T
    title: str


class OperatingExpenseCreateDTO(BasePydanticModel):
    title: ATOperatingExpenseTitle
    # Required, not defaulted: a full-state PUT must not silently reset them.
    type: OperatingExpenseTypeEnum
    include_report: bool
    comment: Optional[ATComment] = None


class OperatingExpenseUpdateDTO(OperatingExpenseCreateDTO): ...


class OperatingExpenseDTO(msgspec.Struct):
    id: ID_T
    title: str
    type: OperatingExpenseTypeEnum
    include_report: bool
    comment: Optional[str]
    status: StatusEnum
    created_at: datetime
    created_by_id: Optional[ID_T]
