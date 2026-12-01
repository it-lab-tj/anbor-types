from anbor_types import ID_T, Command
from anbor_types.handbook.measurement_unit.dto import (
    MeasurementUnitCreateDTO,
    MeasurementUnitUpdateDTO,
)


class MeasurementUnitCreateCommand(MeasurementUnitCreateDTO, Command): ...


class MeasurementUnitUpdateCommand(MeasurementUnitUpdateDTO, Command):
    id: ID_T


class MeasurementUnitDeleteCommand(Command):
    id: ID_T


class MeasurementUnitToggleCommand(Command):
    id: ID_T
