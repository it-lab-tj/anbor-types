from anbor_types import ID_T, Command
from anbor_types.wallet.currency.dto import CurrencyUpdateDTO


# Currencies are templated: a company copies one; only labels and bid are editable.
class CurrencyCreateCommand(Command):
    template_id: ID_T


class CurrencyUpdateCommand(CurrencyUpdateDTO, Command):
    id: ID_T


class CurrencyDeleteCommand(Command):
    id: ID_T


class CurrencyToggleCommand(Command):
    id: ID_T
