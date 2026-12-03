from datetime import datetime
from typing import Annotated, Any, Dict, List

import msgspec
from pydantic import Field

from anbor_types import ID_T, BasePydanticModel

NOTIFICATION_IDS_MAX_COUNT = 50

type ATNotificationIds = Annotated[
    List[ID_T], Field(min_length=1, max_length=NOTIFICATION_IDS_MAX_COUNT)
]


class NotificationIdsDTO(BasePydanticModel):
    ids: ATNotificationIds


class NotificationDTO(msgspec.Struct):
    id: ID_T
    kind: int
    # Free-form by design: header, message, content_type, redirect_url, ids ...
    # whatever the producer put there. The client reads the keys it knows.
    payload: Dict[str, Any]
    is_read: bool
    created_at: datetime
