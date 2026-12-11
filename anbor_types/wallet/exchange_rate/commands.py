from anbor_types import ID_T, Command
from anbor_types.wallet.exchange_rate.dto import (
    ExchangeRateCreateDTO,
    ExchangeRateUpdateDTO,
)


# Rates are history: the newest per currency is current. Only the rate itself
# is editable (a typo); the currency of a row never moves.
class ExchangeRateCreateCommand(ExchangeRateCreateDTO, Command): ...


class ExchangeRateUpdateCommand(ExchangeRateUpdateDTO, Command):
    id: ID_T


class ExchangeRateDeleteCommand(Command):
    id: ID_T


class ExchangeRateToggleCommand(Command):
    id: ID_T
