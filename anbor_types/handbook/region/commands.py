from anbor_types import ID_T, Command
from anbor_types.handbook.region.dto import RegionCreateDTO, RegionUpdateDTO


class RegionCreateCommand(RegionCreateDTO, Command): ...


class RegionUpdateCommand(RegionUpdateDTO, Command):
    id: ID_T


class RegionDeleteCommand(Command):
    id: ID_T


class RegionToggleCommand(Command):
    id: ID_T
