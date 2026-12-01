from anbor_types import ID_T, Command
from anbor_types.wallet.exchange_rate.dto import ExchangeRateCreateDTO


# Rates are history: the newest per currency is current. A mistake is undone by
# deleting it, never by editing it.
class ExchangeRateCreateCommand(ExchangeRateCreateDTO, Command): ...


class ExchangeRateDeleteCommand(Command):
    id: ID_T
