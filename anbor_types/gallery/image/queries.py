from datetime import datetime
from typing import Annotated, Optional

from anbor_types import ID_T, ListQuery, Query
from anbor_types.api.annotated import ATSearch
from anbor_types.common.annotated import ATFilterRange
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class ImageListQuery(ListQuery, metaclass=FilterMeta):
    search: Annotated[Optional[ATSearch], FilterSpec.string()] = None
    folder_id: Annotated[Optional[ID_T], FilterSpec.identifier()] = None
    created_at__rn: Annotated[
        Optional[ATFilterRange[datetime]], FilterSpec.datetime_range()
    ] = None


class ImageDetailedQuery(Query):
    id: ID_T
