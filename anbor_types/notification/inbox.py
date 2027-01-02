from datetime import date
from decimal import Decimal
from typing import Annotated, ClassVar, Dict, TypeAlias

import msgspec

from anbor_types import ID_T
from anbor_types.warehouse.constraints import SUBJECT_NAME_MAX_LENGTH

PRODUCT_NAME_MAX_LENGTH = 300
IMPORT_ERROR_MAX_LENGTH = 512
# A file of bad rows yields one error per row; the rest is counted, not listed.
IMPORT_ERRORS_MAX_COUNT = 50

MATSubjectName = Annotated[str, msgspec.Meta(max_length=SUBJECT_NAME_MAX_LENGTH)]
MATProductName = Annotated[str, msgspec.Meta(max_length=PRODUCT_NAME_MAX_LENGTH)]
MATDays = Annotated[int, msgspec.Meta(ge=0)]
MATCount = Annotated[int, msgspec.Meta(ge=0)]
MATImportError = Annotated[str, msgspec.Meta(max_length=IMPORT_ERROR_MAX_LENGTH)]


class BaseInbox(msgspec.Struct, tag_field="kind", kw_only=True):
    # Shape of the fields; bump on any change. Stored rows keep the one they had.
    version: ClassVar[int] = 1


class OverdueClientItem(msgspec.Struct, kw_only=True):
    subject_id: ID_T
    name: MATSubjectName
    # msgspec cannot put ``ge`` on a Decimal.
    debt: Decimal
    unpaid_days: MATDays


class OverdueClientsInbox(BaseInbox, tag="statistics.overdue_clients"):
    as_of: date
    items: tuple[OverdueClientItem, ...]


class IdleStockItem(msgspec.Struct, kw_only=True):
    storage_id: ID_T
    storage_name: MATSubjectName
    product_id: ID_T
    product_name: MATProductName
    idle_days: MATDays
    frozen_amount: Decimal


class IdleStockInbox(BaseInbox, tag="statistics.idle_stock"):
    as_of: date
    items: tuple[IdleStockItem, ...]


class CatalogImportFailedInbox(BaseInbox, tag="catalog.import_failed"):
    errors: Annotated[
        tuple[MATImportError, ...], msgspec.Meta(max_length=IMPORT_ERRORS_MAX_COUNT)
    ]
    errors_total: MATCount


class CatalogImportSucceededInbox(BaseInbox, tag="catalog.import_succeeded"):
    created_count: MATCount


# ``TypeAlias``, not ``type``: msgspec must see through it.
Inbox: TypeAlias = (
    OverdueClientsInbox
    | IdleStockInbox
    | CatalogImportFailedInbox
    | CatalogImportSucceededInbox
)

# The row stores ``kind`` as a number. Append-only: a stored number never changes meaning.
INBOX_KIND__DB_MAP: Dict[str, int] = {
    "statistics.overdue_clients": 1,
    "statistics.idle_stock": 2,
    "catalog.import_failed": 3,
    "catalog.import_succeeded": 4,
}
INBOX_DB__KIND_MAP: Dict[int, str] = {v: k for k, v in INBOX_KIND__DB_MAP.items()}


def inbox_kind(payload: BaseInbox) -> str:
    return type(payload).__struct_config__.tag  # type: ignore[return-value]
