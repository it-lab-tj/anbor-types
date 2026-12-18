from datetime import datetime
from decimal import Decimal
from typing import Annotated, List, Optional, Tuple, Union

import msgspec
from anbor_types.catalog.catalog_entry.dto import CatalogEntryImageListDTO
from anbor_types.catalog.category.dto import CharacteristicValuePairDTO

from anbor_types import ID_T
from anbor_types.common.dto import NameIdDTO
from anbor_types.identity.user.dto import AuthorInfoShortDTO
from anbor_types.wallet.currency.dto import CurrencyCodeSymbolDTO
from anbor_types.warehouse.business_document.subject.dto import SubjectShortDTO
from anbor_types.warehouse.constants.enums import BusinessDocumentActionEnum


class CatalogEntryHistoryListDTO(msgspec.Struct):
    """One line of a catalog entry's movement history.

    `subject` is the document's other party from the entry's point of view:
    debit on sale, credit on purchase, counterparty on service, storage on
    adjustment, debit on transfer.

    `discount` is a percentage of the line, not a sum, and `amount` is the line
    total with it already applied -- `price * count * (1 - discount / 100)`.
    Both are on the wire because the client shows the discount next to the raw
    `price` it was taken off; recomputing it from `price`/`amount` is not
    possible on a fully discounted line.
    """

    id: ID_T
    business_document_id: ID_T
    action: BusinessDocumentActionEnum
    vendor_code: str
    count: Decimal
    price: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(
            description="Omitted when the caller lacks product.read_purchase_price."
        ),
    ]
    discount: Decimal
    amount: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(
            description="Omitted when the caller lacks product.read_purchase_price."
        ),
    ]
    created_by: AuthorInfoShortDTO
    characteristics: Tuple[CharacteristicValuePairDTO, ...]
    created_at: datetime
    shipped_at: Optional[datetime] = None
    tag: Optional[NameIdDTO] = None
    currency: Optional[CurrencyCodeSymbolDTO] = None
    project: Optional[NameIdDTO] = None
    subject: Optional[SubjectShortDTO] = None
    profit: Optional[Decimal] = None
    # Both of the ENTRY's units, repeated per row to keep a history row
    # self-contained the way `vendor_code` and `characteristics` already are.
    measurement_unit: Optional[NameIdDTO] = None
    second_measurement_unit: Optional[NameIdDTO] = None
    # The LINE's own ratio, not the entry's: NULL means the line was entered in
    # the primary unit, a value means the second one at that rate. Informational
    # -- `count`, `price` and `amount` above are in the primary unit either way.
    measurement_units_ratio: Optional[Decimal] = None


class CatalogEntryProfitHistoryListDTO(msgspec.Struct):
    shipped_at: datetime
    name: str
    count: Decimal
    vendor_code: str
    business_document_id: ID_T
    storage: NameIdDTO
    subject: NameIdDTO
    characteristics: Tuple[CharacteristicValuePairDTO, ...]
    price: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(
            description="Omitted when the caller lacks product.read_purchase_price."
        ),
    ]
    currency: NameIdDTO
    discount: Decimal
    amount: Decimal
    created_by: AuthorInfoShortDTO
    project: NameIdDTO
    # Both in the company's base currency, unlike `price` and `amount`, which
    # are in `currency` -- so never derive one of these from those.
    cost: Decimal
    profit: Decimal
    images: List[CatalogEntryImageListDTO] = msgspec.field(default_factory=list)
