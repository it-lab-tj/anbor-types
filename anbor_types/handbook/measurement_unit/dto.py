from datetime import datetime

import msgspec

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.enums import StatusEnum
from anbor_types.handbook.annotated import (
    ATMeasurementUnitFullname,
    ATMeasurementUnitName,
)


class MeasurementUnitCreateDTO(BasePydanticModel):
    name: ATMeasurementUnitName
    fullname: ATMeasurementUnitFullname


class MeasurementUnitUpdateDTO(MeasurementUnitCreateDTO): ...


class MeasurementUnitDTO(msgspec.Struct):
    id: ID_T
    name: str
    fullname: str
    status: StatusEnum
    created_at: datetime
