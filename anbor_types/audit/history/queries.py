from anbor_types import ID_T, ListQuery
from anbor_types.audit.history.annotated import ATAuditContentType


class AuditActionListQuery(ListQuery): ...


class AuditObjectHistoryQuery(ListQuery):
    """The history of one object: the actions that changed it or its parts."""

    content_type: ATAuditContentType
    content_id: ID_T
