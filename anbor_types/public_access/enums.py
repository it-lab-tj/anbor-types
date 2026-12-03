from enum import StrEnum


class PublicLinkContentTypeEnum(StrEnum):
    """What a public link points at.

    The values are table names, persisted in ``common_publiclink.content_type`` and
    spelled in the public URL.

    ``BUSINESS_DOCUMENT`` is what the old project called a stock-operation group.
    """

    PRODUCT = "catalog_product"
    SERVICE = "catalog_service"
    BUSINESS_DOCUMENT = "warehouse_businessdocument"
