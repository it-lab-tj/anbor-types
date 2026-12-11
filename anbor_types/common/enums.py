from enum import IntEnum, StrEnum


class StatusEnum(IntEnum):
    ACTIVE = 1
    INACTIVE = 0


class ContentTypeEnum(StrEnum):
    """What a persisted ``content_type`` names: the table that holds the row."""

    COUNTERPARTY = "warehouse_subject"
    CASH_DESK = "wallet_cashdesk"
    # One table for every absolute-target rebalance, whoever owns the balance.
    REBALANCE = "wallet_rebalance"
    USER = "identity_user"
    COMPANY = "company_company"
    STOCK_OPERATION = "warehouse_stockoperation"
    BUSINESS_DOCUMENT = "warehouse_businessdocument"
    SERVICE = "catalog_service"
    PRODUCT = "catalog_product"
    LEAD = "identity_lead"
