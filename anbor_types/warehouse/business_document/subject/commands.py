from typing import Optional

from anbor_types import ID_T, BasePydanticModel, Command
from anbor_types.catalog.annotated import ATFileName
from anbor_types.warehouse.business_document.subject.dto import (
    SubjectCreateDTO,
    SubjectRebalanceDTO,
    SubjectUpdateDTO,
)


class SubjectCreateCommand(SubjectCreateDTO, Command): ...


class SubjectUpdateCommand(SubjectUpdateDTO, Command):
    id: ID_T


class SubjectDeleteCommand(BasePydanticModel, Command):
    id: ID_T


class SubjectToggleCommand(BasePydanticModel, Command):
    id: ID_T


class SubjectRebalanceCommand(SubjectRebalanceDTO, Command):
    subject_id: ID_T


class SubjectImportCommand(Command):
    """Clients from a spreadsheet; the whole file is imported or none of it."""

    name: ATFileName
    file: memoryview
    # The cash-flow article opening balances are booked under. Needed only when
    # the file has a non-zero "Сальдо".
    operating_expense_id: Optional[ID_T] = None
