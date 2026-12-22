from datetime import datetime
from typing import Any, List, Literal, Optional

import msgspec

from anbor_types import ID_T


class AuditUserDTO(msgspec.Struct):
    id: ID_T
    full_name: str


class AuditActionListDTO(msgspec.Struct):
    id: ID_T
    # The stored `<content_type>.<action>`, split for the client.
    content_type: str
    action: str
    # The root change record of the action; None only for a header with no records.
    content_id: Optional[ID_T]
    created_at: datetime
    # None for system actions.
    created_by: Optional[AuditUserDTO]
    trace_id: ID_T


type ATAuditState = Literal["created", "updated", "deleted"]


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
    # How `diff` was written; the version of the schema that recorded the change.
    schema_version: int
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
    # None when only the parts changed and the object itself has no record.
    schema_version: Optional[int]
    # `updated` with an empty `diff` when only the parts changed.
    state: ATAuditState
    diff: List[AuditFieldDiffDTO]
    children: List[AuditObjectChangeDTO]
