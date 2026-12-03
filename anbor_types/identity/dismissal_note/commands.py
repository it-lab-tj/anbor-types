from anbor_types import ID_T, Command
from anbor_types.identity.dismissal_note.dto import (
    DismissalNoteCreateDTO,
    DismissalNoteUpdateDTO,
)


class DismissalNoteCreateCommand(DismissalNoteCreateDTO, Command): ...


class DismissalNoteUpdateCommand(DismissalNoteUpdateDTO, Command):
    id: ID_T


class DismissalNoteDeleteCommand(Command):
    id: ID_T


class DismissalNoteConfirmCommand(Command):
    id: ID_T


class DismissalNoteRejectCommand(Command):
    id: ID_T
