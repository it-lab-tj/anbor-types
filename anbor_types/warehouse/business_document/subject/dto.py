from datetime import date, datetime
from decimal import Decimal
from typing import Annotated, List, Optional, Union

import msgspec
from pydantic import Field

from anbor_types import INT_ID_T, ID_T, BasePydanticModel
from anbor_types.catalog.catalog_entry.dto import CatalogEntryImageListDTO
from anbor_types.common.constraints import (
    DECIMAL_BALANCE_DIGITS,
    DECIMAL_BALANCE_PLACES,
    DECIMAL_DISCOUNT_DIGITS,
    DECIMAL_DISCOUNT_PLACES,
)
from anbor_types.common.dto import FileShortDTO, NameIdDTO
from anbor_types.handbook.region.dto import RegionShortDTO
from anbor_types.identity.user.dto import AuthorInfoShortDTO
from anbor_types.wallet.cash_desk.dto import CashDeskShortListDTO
from anbor_types.wallet.constraints import SUBJECT_BALANCE_MAX, SUBJECT_BALANCE_MIN
from anbor_types.wallet.currency.dto import CurrencyShortDTO
from anbor_types.wallet.operating_expense.dto import OperatingExpenseShortListDTO
from anbor_types.warehouse.business_document.subject.queries import (
    SubjectClientHistoryListQuery,
)
from anbor_types.warehouse.annotated import ATSubjectFullName, ATSubjectName
from anbor_types.warehouse.constants.enums import SubjectKindEnum


class SubjectCreateDTO(BasePydanticModel):
    name: ATSubjectName
    kind: SubjectKindEnum
    full_name: Optional[ATSubjectFullName] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    itn: Optional[str] = None
    comment: Optional[str] = None
    index: Optional[int] = None
    tag_id: Optional[ID_T] = None
    region: Optional[ID_T] = None
    information: Optional[str] = None
    commission_share: Optional[Decimal] = Field(
        default=Decimal("0"),
        max_digits=DECIMAL_DISCOUNT_DIGITS,
        decimal_places=DECIMAL_DISCOUNT_PLACES,
        le=Decimal("99"),
    )
    files: Optional[List[ID_T]] = Field(default=None)
    birth_date: Optional[date] = None


class SubjectListDTO(msgspec.Struct):
    id: ID_T
    name: str
    balance: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(
            description="Omitted unless the caller may read this subject's balance: storage.read_balance for a warehouse, or client/performer.read_positive_balance / read_negative_balance according to the sign."
        ),
    ]
    kind: SubjectKindEnum
    created_at: datetime
    status: int
    full_name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    region: Optional[RegionShortDTO] = None
    commission_share: Optional[Decimal] = None
    birth_date: Optional[date] = None


class SubjectCreateResultDTO(SubjectListDTO): ...


class SubjectDetailedDTO(msgspec.Struct):
    id: ID_T
    name: str
    balance: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(
            description="Omitted unless the caller may read this subject's balance: storage.read_balance for a warehouse, or client/performer.read_positive_balance / read_negative_balance according to the sign."
        ),
    ]
    kind: SubjectKindEnum
    created_at: datetime
    updated_at: datetime
    status: int
    full_name: Optional[str] = None
    itn: Optional[str] = None
    address: Optional[str] = None
    comment: Optional[str] = None
    information: Optional[str] = None
    index: Optional[int] = None
    files: Optional[List[FileShortDTO]] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    region: Optional[RegionShortDTO] = None
    commission_share: Optional[Decimal] = None
    birth_date: Optional[date] = None


class SubjectUpdateDTO(BasePydanticModel):
    name: ATSubjectName
    full_name: Optional[ATSubjectFullName] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    itn: Optional[str] = None
    comment: Optional[str] = None
    index: Optional[int] = None
    region: Optional[ID_T] = None
    information: Optional[str] = None
    files: Optional[List[ID_T]] = Field(default=None)
    commission_share: Optional[Decimal] = Field(
        default=Decimal("0"),
        max_digits=DECIMAL_DISCOUNT_DIGITS,
        decimal_places=DECIMAL_DISCOUNT_PLACES,
        le=Decimal("99"),
    )
    birth_date: Optional[date] = None


class SubjectForBusinessDocumentShortDataDTO(msgspec.Struct):
    id: ID_T
    name: str
    balance: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(
            description="Omitted unless the caller may read this subject's balance: storage.read_balance for a warehouse, or client/performer.read_positive_balance / read_negative_balance according to the sign."
        ),
    ]
    kind: SubjectKindEnum


class SubjectShortDTO(msgspec.Struct):
    """A subject plus the role it plays. Use `NameIdDTO` when the kind is
    already implied by the field it sits on."""

    id: ID_T
    name: str
    kind: SubjectKindEnum


class SubjectBalanceDTO(msgspec.Struct):
    id: ID_T
    balance: Decimal


class SubjectRebalanceDTO(BasePydanticModel):
    """Set a subject balance to an absolute target.

    The client sends the new desired balance (`target_balance`); the backend
    computes the signed delta, records an immutable rebalance-history row, and
    writes a single WalletOperation for the delta. No WalletDocument is created.
    """

    target_balance: Annotated[
        Decimal,
        Field(
            ge=SUBJECT_BALANCE_MIN,
            le=SUBJECT_BALANCE_MAX,
            max_digits=DECIMAL_BALANCE_DIGITS,
            decimal_places=DECIMAL_BALANCE_PLACES,
        ),
    ]
    operating_expense_id: ID_T
    comment: str
    files_ids: List[ID_T] = Field(default_factory=list)


class SubjectStockProductsDTO(msgspec.Struct):
    class Characteristics(msgspec.Struct):
        characteristic_id: INT_ID_T
        characteristic: str
        value_id: INT_ID_T
        value: str

    product_id: ID_T
    # None when the stocked lots carry no variant.
    variant_id: Optional[ID_T]
    name: str
    remains: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(description="Omitted when the caller lacks product.read_stock."),
    ]
    measurement_unit: str
    slug: str
    status: int
    # Aggregated cost price of the product in this warehouse: sum(price * remains).
    cost_price: Annotated[
        Union[Decimal, msgspec.UnsetType],
        msgspec.Meta(
            description="Omitted when the caller lacks product.read_purchase_price."
        ),
    ]
    # Last confirmed sale date of the product (across the company). None if never sold.
    last_sold_date: Optional[datetime] = None
    images: List[CatalogEntryImageListDTO] = msgspec.field(default_factory=list)
    # The variant's characteristics, resolved to names. Empty when the lots
    # carry no variant. Same data as `CharacteristicValuePairDTO` under the
    # shorter field names this DTO shipped with.
    characteristics: List[Characteristics] = msgspec.field(default_factory=list)


class SubjectRebalanceResultDTO(msgspec.Struct):
    subject_id: ID_T
    previous_balance: Decimal
    new_balance: Decimal


class SubjectRebalanceHistoryListDTO(msgspec.Struct):
    """Row of the immutable rebalance history. Field names follow the model;
    `diff` is `new_balance - previous_balance` (None on the very first
    rebalance, where no previous balance was recorded)."""

    id: ID_T
    new_balance: Decimal
    created_at: datetime
    previous_balance: Optional[Decimal] = None
    diff: Optional[Decimal] = None
    created_by: Optional[AuthorInfoShortDTO] = None


class SubjectClientHistoryListDTO(msgspec.Struct):
    id: ID_T
    kind: SubjectClientHistoryListQuery.SubjectClientHistoryEnum
    amount: Decimal
    created_at: datetime
    confirmed_at: datetime
    cash_desk: CashDeskShortListDTO
    created_by: Optional[AuthorInfoShortDTO] = None
    subject: Optional[NameIdDTO] = None
    operating_expense: Optional[OperatingExpenseShortListDTO] = None
    business_document_id: Optional[ID_T] = None
    currency: Optional[CurrencyShortDTO] = None
    vendor_code: Optional[str] = None


class SubjectImportResultDTO(BasePydanticModel):
    created_count: int
