from typing import Annotated, Optional

from anbor_types import ID_T, ListQuery, Query
from anbor_types.api.annotated import ATSearch
from anbor_types.api.filter_specs import AFStatus
from anbor_types.api.queries import ShortListQuery
from anbor_types.handbook.enums import OperatingExpenseTypeEnum
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class OperatingExpenseShortListQuery(ShortListQuery): ...


class OperatingExpenseListQuery(ListQuery, metaclass=FilterMeta):
    search: Annotated[Optional[ATSearch], FilterSpec.string()] = None
    status: AFStatus
    type: Annotated[
        Optional[OperatingExpenseTypeEnum], FilterSpec.enum(OperatingExpenseTypeEnum)
    ] = None
    include_report: Annotated[Optional[bool], FilterSpec.boolean()] = None


class OperatingExpenseDetailedQuery(Query):
    id: ID_T
