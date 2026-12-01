from anbor_types import ID_T, Command


# Currencies are templated: a company copies one, and it is never edited.
class CurrencyCreateCommand(Command):
    template_id: ID_T


class CurrencyDeleteCommand(Command):
    id: ID_T


class CurrencyToggleCommand(Command):
    id: ID_T
