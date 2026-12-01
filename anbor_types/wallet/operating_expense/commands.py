from anbor_types import ID_T, Command
from anbor_types.wallet.operating_expense.dto import (
    OperatingExpenseCreateDTO,
    OperatingExpenseUpdateDTO,
)


class OperatingExpenseCreateCommand(OperatingExpenseCreateDTO, Command): ...


class OperatingExpenseUpdateCommand(OperatingExpenseUpdateDTO, Command):
    id: ID_T


class OperatingExpenseDeleteCommand(Command):
    id: ID_T


class OperatingExpenseToggleCommand(Command):
    id: ID_T
