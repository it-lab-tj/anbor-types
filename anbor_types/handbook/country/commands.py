from anbor_types import ID_T, Command
from anbor_types.handbook.country.dto import CountryCreateDTO


class CountryCreateCommand(CountryCreateDTO, Command): ...


class CountryDeleteCommand(Command):
    id: ID_T


class CountryToggleCommand(Command):
    id: ID_T
