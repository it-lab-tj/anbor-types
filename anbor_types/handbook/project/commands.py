from anbor_types import ID_T, Command
from anbor_types.handbook.project.dto import ProjectCreateDTO, ProjectUpdateDTO


class ProjectCreateCommand(ProjectCreateDTO, Command): ...


class ProjectUpdateCommand(ProjectUpdateDTO, Command):
    id: ID_T


class ProjectDeleteCommand(Command):
    id: ID_T


class ProjectToggleCommand(Command):
    id: ID_T
