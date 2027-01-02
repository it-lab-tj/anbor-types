from datetime import datetime
from typing import Annotated, List

import msgspec
from pydantic import Field

from anbor_types import ID_T, BasePydanticModel
from anbor_types.notification.inbox import Inbox

NOTIFICATION_IDS_MAX_COUNT = 50

type ATNotificationIds = Annotated[
    List[ID_T], Field(min_length=1, max_length=NOTIFICATION_IDS_MAX_COUNT)
]


class NotificationIdsDTO(BasePydanticModel):
    ids: ATNotificationIds


class InboxNotificationDTO(msgspec.Struct):
    id: ID_T
    kind: int
    # The payload's shape; read it together with ``payload.kind``.
    version: int
    payload: Inbox
    is_read: bool
    created_at: datetime
