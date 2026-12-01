from datetime import datetime
from typing import Optional

import msgspec

from anbor_types import ID_T


class AuditActionListDTO(msgspec.Struct):
    id: ID_T
    # `<content_type>.<action>`
    action: str
    created_at: datetime
    # None for system actions.
    created_by_id: Optional[ID_T]
    trace_id: ID_T
