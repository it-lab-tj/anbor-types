from typing import Annotated, Optional

from anbor_types import ID_T, ListQuery, Query
from anbor_types.identity.constants import DismissalNoteStatusEnum
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class DismissalNoteListQuery(ListQuery, metaclass=FilterMeta):
    staff_member_id: Annotated[Optional[ID_T], FilterSpec.identifier()] = None
    created_by_id: Annotated[Optional[ID_T], FilterSpec.identifier()] = None
    confirmed_by_id: Annotated[Optional[ID_T], FilterSpec.identifier()] = None
    status: Annotated[
        Optional[DismissalNoteStatusEnum], FilterSpec.enum(DismissalNoteStatusEnum)
    ] = None


class DismissalNoteDetailedQuery(Query):
    id: ID_T
