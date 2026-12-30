from datetime import datetime
from decimal import Decimal
from typing import List, Optional, Union

import msgspec

from anbor_types import ID_T
from anbor_types.catalog.product.dto import ProductDetailedDTO
from anbor_types.catalog.service.dto import ServiceDetailedDTO
from anbor_types.public_access.enums import PublicLinkContentTypeEnum
from anbor_types.warehouse.business_document.adjustment.dto import (
    AdjustmentDocumentDetailedDTO,
)
from anbor_types.warehouse.business_document.purchase.dto import (
    PurchaseDocumentDetailedDTO,
)
from anbor_types.warehouse.business_document.sale.dto import SaleDocumentDetailedDTO
from anbor_types.warehouse.business_document.service.dto import (
    ServiceDocumentDetailedDTO,
)
from anbor_types.warehouse.business_document.transfer.dto import (
    TransferDocumentDetailedDTO,
)
from anbor_types.wallet.constants import WalletDocumentKindEnum


class PublicLinkDTO(msgspec.Struct):
    """A ``common_publiclink`` row, as far as resolving one needs it.

    ``company_id`` is the point of the whole struct: a public request carries no
    user, so the execution context has no company and the link row is the only
    thing that can scope the content lookup.
    """

    id: ID_T
    company_id: ID_T
    content_type: str
    ref_id: str
    is_active: bool
    is_disposal: bool
    available_until: Optional[datetime]


class PublicRelatedDocumentDTO(msgspec.Struct):
    """A money document paying a shared business document.

    Deliberately narrow: whoever holds the link reads it, so no ids, author,
    counterparty or expense article.
    """

    kind: WalletDocumentKindEnum
    amount: Decimal
    confirmed_at: datetime
    currency: Optional[str] = None
    cash_desk: Optional[str] = None


# Subclasses rather than a field on the shared DTOs: the authenticated routes
# return those, and fetch related documents on their own.
class PublicSaleDocumentDTO(SaleDocumentDetailedDTO):
    related_documents: List[PublicRelatedDocumentDTO] = msgspec.field(
        default_factory=list
    )


class PublicPurchaseDocumentDTO(PurchaseDocumentDetailedDTO):
    related_documents: List[PublicRelatedDocumentDTO] = msgspec.field(
        default_factory=list
    )


class PublicTransferDocumentDTO(TransferDocumentDetailedDTO):
    related_documents: List[PublicRelatedDocumentDTO] = msgspec.field(
        default_factory=list
    )


class PublicAdjustmentDocumentDTO(AdjustmentDocumentDetailedDTO):
    related_documents: List[PublicRelatedDocumentDTO] = msgspec.field(
        default_factory=list
    )


class PublicServiceDocumentDTO(ServiceDocumentDetailedDTO):
    related_documents: List[PublicRelatedDocumentDTO] = msgspec.field(
        default_factory=list
    )


#: What a resolved public link yields: the same record the authenticated routes
#: return, documents additionally carrying what was paid against them.
PublicLinkContentDTO = Union[
    ProductDetailedDTO,
    ServiceDetailedDTO,
    PublicSaleDocumentDTO,
    PublicPurchaseDocumentDTO,
    PublicTransferDocumentDTO,
    PublicAdjustmentDocumentDTO,
    PublicServiceDocumentDTO,
]

__all__ = [
    "PublicLinkContentDTO",
    "PublicLinkContentTypeEnum",
    "PublicLinkDTO",
    "PublicAdjustmentDocumentDTO",
    "PublicPurchaseDocumentDTO",
    "PublicRelatedDocumentDTO",
    "PublicSaleDocumentDTO",
    "PublicServiceDocumentDTO",
    "PublicTransferDocumentDTO",
]
