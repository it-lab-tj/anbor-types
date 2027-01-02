from datetime import datetime
from typing import List, Optional, Annotated, Union
from uuid import UUID

import msgspec
from anbor_types.utils.functions import parse_single_line_str

from anbor_types.common.annotated import (
    ATInformationStr,
    ATAddress,
    ATDescription,
    ATAppVersion,
)
from pydantic import Field, StringConstraints, BeforeValidator

from anbor_types import ID_T, BasePydanticModel, Command
from anbor_types.common.dto import FileShortDTO, NameIdDTO
from anbor_types.identity.annotated import (
    ATPersonName,
    ATUserName,
    ATEmail,
    ATPhone,
    ATOtp,
    ATOtpBase64,
)
from anbor_types.identity.constants import UserSessionPlatformEnum
from anbor_types.identity.constraints import USER_SESSION_DEVICE_NAME_MAX_LENGTH
from anbor_types import IPAddressT


class AuthorInfoShortDTO(msgspec.Struct):
    id: ID_T
    full_name: str


class StaffMemberShortDTO(msgspec.Struct):
    id: ID_T
    full_name: str


# --------------------------------------------------------------------------- #
# Staff member CRUD
#
# `Staff` is only a *kind* of user (`role == STAFF`); these DTOs describe the
# staff-management surface. Input DTOs stay plain (validation lives in the
# app-layer validators); read DTOs are msgspec.Struct for fast serialization.
# --------------------------------------------------------------------------- #


class StaffMemberCreateDTO(BasePydanticModel):
    username: ATUserName
    email: ATEmail
    first_name: ATPersonName
    last_name: ATPersonName
    # Phone is required by the domain user-creation validation profile.
    phone: ATPhone
    information: Optional[ATInformationStr] = None
    address: Optional[ATAddress] = None
    description: Optional[ATDescription] = None
    avatar_id: Optional[ID_T] = None
    job_position_id: Optional[ID_T] = None
    files: Optional[List[ID_T]] = Field(default=None)


class StaffMemberUpdateDTO(BasePydanticModel):
    email: ATEmail
    first_name: ATPersonName
    last_name: ATPersonName
    phone: ATPhone
    information: Optional[ATInformationStr] = None
    address: Optional[ATAddress] = None
    description: Optional[ATDescription] = None
    avatar_id: Optional[ID_T] = None
    job_position_id: Optional[ID_T] = None
    files: Optional[List[ID_T]] = Field(default=None)


class StaffMemberCreateResultDTO(msgspec.Struct):
    id: ID_T
    username: str
    email: str
    full_name: str


class StaffMemberListDTO(msgspec.Struct):
    id: ID_T
    username: str
    status: int
    created_at: datetime
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    avatar_url: Optional[str] = None
    job_position: Optional[NameIdDTO] = None
    # Filed but not yet confirmed or rejected: the employee is still active.
    pending_dismissal_note_id: Optional[ID_T] = None


class StaffMemberDetailedDTO(msgspec.Struct):
    id: ID_T
    username: str
    status: int
    created_at: datetime
    updated_at: datetime
    email_confirmed: bool
    phone_confirmed: bool
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    information: Optional[str] = None
    address: Optional[str] = None
    description: Optional[str] = None
    avatar_url: Optional[str] = None
    company: Optional[NameIdDTO] = None
    job_position: Optional[NameIdDTO] = None
    files: Optional[List[FileShortDTO]] = None


# --------------------------------------------------------------------------- #
# Confirmations
#
# Kind-agnostic: the same request shape serves invitation, email and phone
# confirmation. The kind is carried by the route, never by the body, so a caller
# cannot present a token issued for one purpose as another.
# --------------------------------------------------------------------------- #


class UserConfirmationRequestDTO(BasePydanticModel):
    """Body of every confirmation request.

    `otp` is the **decoded** secret: the emailed link carries a base64 token and
    the client decodes it before posting.
    """

    otp: Union[ATOtp | ATOtpBase64]


class UserAuthMeta(BasePydanticModel):
    platform: UserSessionPlatformEnum
    device_id: Optional[UUID] = None
    device_name: Annotated[
        Optional[str],
        StringConstraints(min_length=1, max_length=USER_SESSION_DEVICE_NAME_MAX_LENGTH),
        BeforeValidator(parse_single_line_str),
    ] = None
    app_version: Optional[ATAppVersion] = None

    # Settable after init. Must be set after init. NOT Optional on usage after controller.
    ip: Optional[IPAddressT] = Field(init=False, default=None)

    def set_ip(self, ip: IPAddressT) -> None:
        object.__setattr__(self, "ip", ip)


class UserAccountDeactivateRequestCommand(Command):
    id: ID_T


class UserAccountDeactivateConfirmCommand(Command):
    # The account whose latest deactivation code is checked: without it a code
    # could only be found by guessing it, with nothing to count failures against.
    id: ID_T
    otp: ATOtp


class UserSessionsLogoutDTO(BasePydanticModel):
    family_ids: Annotated[
        list[ID_T],
        Field(max_length=100),
    ]
