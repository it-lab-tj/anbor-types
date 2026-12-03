from datetime import datetime
from typing import Annotated, Optional

import msgspec
from pydantic import StringConstraints

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.annotated import ATDescription, ATSingleLineStr
from anbor_types.identity.constants import DismissalNoteStatusEnum
from anbor_types.identity.user.dto import StaffMemberShortDTO

DISMISSAL_REASON_MAX_LENGTH = 255

type ATDismissalReason = Annotated[
    ATSingleLineStr,
    StringConstraints(
        min_length=1, max_length=DISMISSAL_REASON_MAX_LENGTH, strip_whitespace=True
    ),
]


class DismissalNoteUpdateDTO(BasePydanticModel):
    """Full state of what the author may change; the employee never changes."""

    reason: ATDismissalReason
    description: Optional[ATDescription] = None
    # An object-bucket file; None means no attachment.
    file_id: Optional[ID_T] = None


class DismissalNoteCreateDTO(DismissalNoteUpdateDTO):
    staff_member_id: ID_T


class DismissalNoteDTO(msgspec.Struct):
    id: ID_T
    staff_member: StaffMemberShortDTO
    status: DismissalNoteStatusEnum
    reason: str
    description: Optional[str]
    file: Optional[str]
    created_by: StaffMemberShortDTO
    confirmed_by: Optional[StaffMemberShortDTO]
    confirm_date: Optional[datetime]
    created_at: datetime
