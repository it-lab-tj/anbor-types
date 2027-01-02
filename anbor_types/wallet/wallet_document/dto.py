from datetime import datetime
from decimal import Decimal
from typing import Annotated, List, Optional, Self

import msgspec
from anbor_types.utils.functions import get_now_utc
from pydantic import Field, model_validator
from pydantic_core import PydanticCustomError

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.annotated import (
    ATComment,
    ATDatetimeDefault,
    ATFileIds,
    ATPrice,
)
from anbor_types.common.dto import FileShortDTO, NameIdDTO
from anbor_types.common.enums import ContentTypeEnum
from anbor_types.wallet.cash_desk.dto import CashDeskShortListDTO
from anbor_types.handbook.project.dto import ProjectShortListDTO
from anbor_types.identity.user.dto import AuthorInfoShortDTO
from anbor_types.storage.counterparty.dto import CounterpartyShortDTO
from anbor_types.wallet.currency.dto import CurrencyShortDTO, CurrencyShortListDTO
from anbor_types.wallet.constants import WalletDocumentKindEnum
from anbor_types.wallet.operating_expense.dto import OperatingExpenseShortListDTO
from anbor_types.api.constants import DECIMAL_ZERO


class WalletDocumentListDTO(msgspec.Struct):
    id: ID_T
    amount: Decimal
    confirmed_at: datetime
    kind: WalletDocumentKindEnum
    created_at: datetime
    number: str
    rate: Decimal
    cash_desk: Optional[CashDeskShortListDTO] = None
    created_by: Optional[AuthorInfoShortDTO] = None
    subject: Optional[NameIdDTO] = None
    operating_expense: Optional[OperatingExpenseShortListDTO] = None
    business_document_id: Optional[ID_T] = None
    currency: Optional[CurrencyShortDTO] = None
    vendor_code: Optional[str] = None


class WalletDocumentDetailedDTO(msgspec.Struct):
    """Detailed wallet document (income/expense payment).

    `vendor_code` / `storage` come from the referenced business document and
    are None when the document has no business-document reference. `receiver`
    is the payment counterparty (transfers, whose content is a cash desk, get
    None for now).
    """

    id: ID_T
    amount: Decimal
    kind: WalletDocumentKindEnum
    created_at: datetime
    confirmed_at: datetime
    rate: Decimal
    # «Сумма прописью» — `amount` written out in Russian words, built with
    # `numeric_funcs.get_capstone` at the repository. Printed on documents.
    capstone: str
    number: str
    converted_capstone: Optional[str]
    operating_expense: OperatingExpenseShortListDTO
    created_by: Optional[AuthorInfoShortDTO] = None
    vendor_code: Optional[str] = None
    cash_desk: Optional[CashDeskShortListDTO] = None
    business_document_id: Optional[ID_T] = None
    receiver: Optional[CounterpartyShortDTO] = None
    storage: Optional[NameIdDTO] = None
    currency: Optional[CurrencyShortListDTO] = None
    project: Optional[ProjectShortListDTO] = None
    comment: Optional[str] = None
    files: Optional[List[FileShortDTO]] = None


class WalletDocumentCreateDTO(BasePydanticModel):
    amount: Annotated[ATPrice, Field(gt=DECIMAL_ZERO)]
    cash_desk_id: ID_T
    comment: ATComment
    confirmed_at: ATDatetimeDefault = Field(default_factory=get_now_utc)
    content_id: Optional[ID_T] = None
    content_type: Optional[ContentTypeEnum] = None
    currency_id: ID_T
    files_ids: List[ID_T]
    operating_expense_id: ID_T
    project_id: ID_T
    rate: Decimal
    kind: WalletDocumentKindEnum
    business_document_id: Optional[ID_T] = None

    @model_validator(mode="after")
    @classmethod
    def validate(cls, v: Self) -> Self:
        if v.content_type is None and v.content_id is not None:
            field = "content_type"

        elif v.content_id is None and v.content_type is not None:
            field = "content_id"

        else:
            return v

        raise PydanticCustomError(
            "missing_paired_field",
            "{field} is required when its pair is set",
            {"field": field},
        )


class WalletDocumentUpdateDTO(BasePydanticModel):
    amount: Annotated[ATPrice, Field(gt=DECIMAL_ZERO)]
    files_ids: List[ID_T]
    comment: ATComment
    project_id: ID_T
    operating_expense_id: ID_T


class WalletDocumentTransferCreateDTO(BasePydanticModel):
    """Single-currency transfer between two cash desks (API input only).

    Double-entry: `debit_id` is the destination desk (receives money,
    increased), `credit_id` is the source desk (money leaves, decreased). The
    same `amount` moves on both sides; no currency conversion. The handler
    turns this into one wallet document (type=TRANSFER) + two wallet operations.
    """

    debit_id: ID_T
    credit_id: ID_T
    amount: Decimal
    operating_expense_id: ID_T
    comment: str
    confirmed_at: ATDatetimeDefault = Field(default_factory=get_now_utc)
    file_ids: Optional[ATFileIds] = Field(default=None)


class WalletTransferListDTO(msgspec.Struct):
    """Transfer as shown in lists / returned on create.

    `debit` is the destination desk (increased), `credit` the source desk
    (decreased) — the new names for the legacy cash_desk_to / cash_desk_from.
    """

    id: ID_T
    debit: CashDeskShortListDTO
    credit: CashDeskShortListDTO
    amount: Decimal
    number: str
    confirmed_at: datetime
    created_at: datetime
    created_by: AuthorInfoShortDTO
    operating_expense: OperatingExpenseShortListDTO
    files: List[FileShortDTO]
    comment: Optional[str] = None
