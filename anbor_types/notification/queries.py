from typing import Annotated, Optional

from anbor_types import ListQuery
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class NotificationListQuery(ListQuery, metaclass=FilterMeta):
    # None: read and unread together.
    is_read: Annotated[Optional[bool], FilterSpec.boolean()] = None
