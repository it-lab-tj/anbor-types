from datetime import datetime
from typing import Annotated, List, Literal, Optional

import msgspec
from pydantic import Field, StringConstraints

from anbor_types import ID_T, Command, Query
from anbor_types.identity.company.profile import CompanySettingsDTO
from anbor_types.common.dto import FileShortDTO, NameIdDTO, TitleIdDTO


class MeQuery(Query):
    """The caller's own account."""


class UserSettingsSubjectDTO(msgspec.Struct):
    id: ID_T
    name: str
    full_name: Optional[str] = None


class UserSettingsDTO(msgspec.Struct):
    """The user's saved defaults, referenced objects resolved. One that no longer
    exists reads as null."""

    storage: Optional[UserSettingsSubjectDTO] = None
    customer: Optional[UserSettingsSubjectDTO] = None
    supplier: Optional[UserSettingsSubjectDTO] = None
    cash_desk: Optional[TitleIdDTO] = None
    project: Optional[NameIdDTO] = None
    performer: Optional[ID_T] = None
    start_screen: Optional[str] = None
    font_size: Optional[int] = None
    theme: Optional[int] = None
    items_per_page: Optional[int] = None


class MeDTO(msgspec.Struct):
    id: ID_T
    username: str
    role: str
    email_confirmed: bool
    phone_confirmed: bool
    settings: UserSettingsDTO
    files: List[FileShortDTO]
    job_positions: List[NameIdDTO]
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None
    information: Optional[str] = None
    avatar_url: Optional[str] = None
    last_login: Optional[datetime] = None
    company: Optional[NameIdDTO] = None
    company_settings: Optional[CompanySettingsDTO] = None


class UserSettingsUpdateCommand(Command):
    """Full state of the caller's defaults: an omitted key is cleared."""

    storage: Optional[ID_T] = None
    customer: Optional[ID_T] = None
    supplier: Optional[ID_T] = None
    cash_desk: Optional[ID_T] = None
    project: Optional[ID_T] = None
    performer: Optional[ID_T] = None
    start_screen: Optional[
        Annotated[
            str, StringConstraints(max_length=100, pattern=r"^[^\x00-\x1f\x7f]*$")
        ]
    ] = None
    # 1 normal, 2 medium, 3 large, 4 x-large
    font_size: Optional[Literal[1, 2, 3, 4]] = None
    # 1 light, 2 dark
    theme: Optional[Literal[1, 2]] = None
    items_per_page: Optional[Annotated[int, Field(ge=1, le=100)]] = None
