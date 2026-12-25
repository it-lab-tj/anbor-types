from typing import Literal

from anbor_types.common.enums import ContentTypeEnum

# Objects that have a history of their own. Link rows only show up as children.
# Values are the stored content types (table names), as in every response.
type ATAuditContentType = Literal[
    ContentTypeEnum.PURCHASE_DOCUMENT,
    ContentTypeEnum.SALE_DOCUMENT,
    ContentTypeEnum.TRANSFER_DOCUMENT,
    ContentTypeEnum.ADJUSTMENT_DOCUMENT,
    ContentTypeEnum.SERVICE_DOCUMENT,
    ContentTypeEnum.WALLET_DOCUMENT,
    ContentTypeEnum.CASH_DESK,
    ContentTypeEnum.REBALANCE,
    ContentTypeEnum.CURRENCY,
    ContentTypeEnum.EXCHANGE_RATE,
    ContentTypeEnum.PRODUCT,
    ContentTypeEnum.SERVICE,
    ContentTypeEnum.CATEGORY,
    ContentTypeEnum.MEASUREMENT_UNIT,
    ContentTypeEnum.COUNTRY,
    ContentTypeEnum.REGION,
    ContentTypeEnum.PROJECT,
    ContentTypeEnum.OPERATING_EXPENSE,
    ContentTypeEnum.TAG,
    ContentTypeEnum.PROMOTION,
    ContentTypeEnum.COUNTERPARTY,
    ContentTypeEnum.COMPANY,
    ContentTypeEnum.USER,
    ContentTypeEnum.JOB_POSITION,
    ContentTypeEnum.DISMISSAL_NOTE,
    ContentTypeEnum.API_KEY,
    ContentTypeEnum.FOLDER,
    ContentTypeEnum.IMAGE,
    ContentTypeEnum.FILE,
    ContentTypeEnum.PUBLIC_LINK,
    ContentTypeEnum.MODULE,
    ContentTypeEnum.HANDSHAKE,
]
