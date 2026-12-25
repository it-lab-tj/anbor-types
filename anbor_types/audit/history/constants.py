from enum import StrEnum


class AuditModuleEnum(StrEnum):
    """The prefix of the stored content type: `warehouse` for
    `warehouse_saledocument`. Reports are absent: they only read, so the audit
    never records them."""

    WAREHOUSE = "warehouse"
    WALLET = "wallet"
    CATALOG = "catalog"
    HANDBOOK = "handbook"
    IDENTITY = "identity"
    COMPANY = "company"
    GALLERY = "gallery"
    MODULE = "module"
    COMMON = "common"


class AuditActionEnum(StrEnum):
    CREATE = "create"
    UPDATE = "update"
    DELETE = "delete"
    TOGGLE = "toggle"
    CONFIRM = "confirm"
    REJECT = "reject"
    REBALANCE = "rebalance"
    IMPORT = "import"
    DUPLICATE = "duplicate"
    MOVE = "move"
    UPLOAD = "upload"
