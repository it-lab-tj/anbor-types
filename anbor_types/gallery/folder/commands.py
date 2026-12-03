from anbor_types import ID_T, Command
from anbor_types.gallery.folder.dto import FolderCreateDTO, FolderUpdateDTO


class FolderCreateCommand(FolderCreateDTO, Command): ...


class FolderUpdateCommand(FolderUpdateDTO, Command):
    id: ID_T


class FolderDeleteCommand(Command):
    id: ID_T
