from typing import Annotated, Optional

from anbor_types import ID_T, ListQuery, Query
from anbor_types.api.annotated import ATSearch
from anbor_types.api.filter_specs import AFStatus
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class RegionListQuery(ListQuery, metaclass=FilterMeta):
    search: Annotated[Optional[ATSearch], FilterSpec.string()] = None
    status: AFStatus


class RegionDetailedQuery(Query):
    id: ID_T
