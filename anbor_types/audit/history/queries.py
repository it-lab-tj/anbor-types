from typing import Annotated

from anbor_types import ID_T, ListQuery
from anbor_types.audit.history.annotated import ATAuditContentType
from anbor_types.audit.history.constants import AuditActionEnum, AuditModuleEnum
from anbor_types.common.annotated import ATDatetimeRN
from anbor_types.utils.filter.meta import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class AuditActionListQuery(ListQuery, metaclass=FilterMeta):
    created_by_id: Annotated[ID_T, FilterSpec.identifier(description="По сотруднику")]

    created_at__rn: ATDatetimeRN

    action: Annotated[
        AuditActionEnum,
        FilterSpec.enum(AuditActionEnum, description="По действию"),
    ]

    module: Annotated[
        AuditModuleEnum,
        FilterSpec.enum(
            AuditModuleEnum,
            description="По модулю: префикс типа объекта",
        ),
    ]


class AuditObjectHistoryQuery(ListQuery):
    """The history of one object: the actions that changed it or its parts."""

    content_type: ATAuditContentType
    content_id: ID_T
