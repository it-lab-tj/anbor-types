from typing import Annotated, Optional

from anbor_types import ID_T, ListQuery, Query
from anbor_types.api.annotated import ATSearch
from anbor_types.api.filter_specs import AFStatus
from anbor_types.api.queries import ShortListQuery
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class ProjectShortListQuery(ShortListQuery): ...


class ProjectListQuery(ListQuery, metaclass=FilterMeta):
    search: Annotated[Optional[ATSearch], FilterSpec.string()] = None
    status: AFStatus


class ProjectDetailedQuery(Query):
    id: ID_T
