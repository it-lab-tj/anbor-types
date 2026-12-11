from datetime import datetime
from typing import Any, List, Literal, Optional

import msgspec

from anbor_types import ID_T


class AuditActionListDTO(msgspec.Struct):
    id: ID_T
    # `<content_type>.<action>`
    action: str
    created_at: datetime
    # None for system actions.
    created_by_id: Optional[ID_T]
    trace_id: ID_T


type ATAuditState = Literal["created", "updated", "deleted"]


class AuditUserDTO(msgspec.Struct):
    id: ID_T
    full_name: str


class AuditRefDTO(msgspec.Struct):
    """The value of a field that points at another object."""

    id: str
    # How the target reads now; null once it is gone or if it has nothing to show.
    repr: Optional[str]


class AuditFieldDiffDTO(msgspec.Struct):
    key: str
    # An `AuditRefDTO` for references, otherwise the stored value.
    old: Any
    new: Any


class AuditObjectChangeDTO(msgspec.Struct):
    """A changed part of the object: a document line, a category's characteristic..."""

    content_type: str
    content_id: ID_T
    repr: Optional[str]
    state: ATAuditState
    diff: List[AuditFieldDiffDTO]


class AuditObjectHistoryDTO(msgspec.Struct):
    action_id: ID_T
    # `<content_type>.<action>`
    action: str
    created_at: datetime
    # None for system actions.
    created_by: Optional[AuditUserDTO]
    content_type: str
    content_id: ID_T
    # `updated` with an empty `diff` when only the parts changed.
    state: ATAuditState
    diff: List[AuditFieldDiffDTO]
    children: List[AuditObjectChangeDTO]
