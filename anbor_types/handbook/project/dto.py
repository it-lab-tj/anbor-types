from datetime import datetime
from typing import List, Optional

import msgspec
from pydantic import Field

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.annotated import ATDatetime, ATFileIds
from anbor_types.common.dto import FileShortDTO
from anbor_types.common.enums import StatusEnum
from anbor_types.handbook.annotated import ATProjectDescription, ATProjectName


class ProjectShortListDTO(msgspec.Struct):
    id: ID_T
    name: str


class ProjectCreateDTO(BasePydanticModel):
    name: ATProjectName
    description: Optional[ATProjectDescription] = None
    # None is "now".
    start_date: Optional[ATDatetime] = None
    finish_date: Optional[ATDatetime] = None
    files_ids: ATFileIds = Field(default_factory=list)


class ProjectUpdateDTO(ProjectCreateDTO):
    # Required here: on a full-state PUT, "missing" must not move the start to now.
    start_date: ATDatetime


class ProjectListDTO(msgspec.Struct):
    id: ID_T
    name: str
    description: Optional[str]
    start_date: datetime
    finish_date: Optional[datetime]
    status: StatusEnum
    created_at: datetime


class ProjectDetailedDTO(ProjectListDTO):
    files: List[FileShortDTO]
