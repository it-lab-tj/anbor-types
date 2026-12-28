from typing import Literal

from anbor_types.common.enums import ContentTypeEnum

# Objects that have a history of their own. Link rows only show up as children.
# `.value`: msgspec cannot take enum members inside a ``Literal``.
type ATAuditContentType = Literal[
    ContentTypeEnum.PURCHASE_DOCUMENT.value,
    ContentTypeEnum.SALE_DOCUMENT.value,
    ContentTypeEnum.TRANSFER_DOCUMENT.value,
    ContentTypeEnum.ADJUSTMENT_DOCUMENT.value,
    ContentTypeEnum.SERVICE_DOCUMENT.value,
    ContentTypeEnum.WALLET_DOCUMENT.value,
    ContentTypeEnum.CASH_DESK.value,
    ContentTypeEnum.REBALANCE.value,
    ContentTypeEnum.CURRENCY.value,
    ContentTypeEnum.EXCHANGE_RATE.value,
    ContentTypeEnum.PRODUCT.value,
    ContentTypeEnum.SERVICE.value,
    ContentTypeEnum.CATEGORY.value,
    ContentTypeEnum.MEASUREMENT_UNIT.value,
    ContentTypeEnum.COUNTRY.value,
    ContentTypeEnum.REGION.value,
    ContentTypeEnum.PROJECT.value,
    ContentTypeEnum.OPERATING_EXPENSE.value,
    ContentTypeEnum.TAG.value,
    ContentTypeEnum.PROMOTION.value,
    ContentTypeEnum.COUNTERPARTY.value,
    ContentTypeEnum.COMPANY.value,
    ContentTypeEnum.USER.value,
    ContentTypeEnum.JOB_POSITION.value,
    ContentTypeEnum.DISMISSAL_NOTE.value,
    ContentTypeEnum.API_KEY.value,
    ContentTypeEnum.FOLDER.value,
    ContentTypeEnum.IMAGE.value,
    ContentTypeEnum.FILE.value,
    ContentTypeEnum.PUBLIC_LINK.value,
    ContentTypeEnum.MODULE.value,
    ContentTypeEnum.HANDSHAKE.value,
]
