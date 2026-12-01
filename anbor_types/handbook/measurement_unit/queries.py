from typing import Annotated, Optional

from anbor_types import ID_T, ListQuery, Query
from anbor_types.api.annotated import ATSearch
from anbor_types.api.filter_specs import AFStatus
from anbor_types.api.queries import ShortListQuery
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class MeasurementUnitShortListQuery(ShortListQuery): ...


class MeasurementUnitListQuery(ListQuery, metaclass=FilterMeta):
    # Matches `name` or `fullname`.
    search: Annotated[Optional[ATSearch], FilterSpec.string()] = None
    status: AFStatus


class MeasurementUnitDetailedQuery(Query):
    id: ID_T
