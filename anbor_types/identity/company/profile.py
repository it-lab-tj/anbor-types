import re
from datetime import datetime
from decimal import Decimal
from typing import Annotated, Optional
from zoneinfo import available_timezones

import msgspec
from pydantic import AfterValidator, Field, StringConstraints, model_validator

from anbor_types import ID_T, BasePydanticModel, Command, Query
from anbor_types.catalog.enums import BusinessOrientationEnum
from anbor_types.common.annotated import ATSingleLineStr
from anbor_types.identity.annotated import ATEmail

COMPANY_NAME_MAX_LENGTH = 200
COMPANY_DESCRIPTION_MAX_LENGTH = 2000
COMPANY_ADDRESS_MAX_LENGTH = 500
COMPANY_PHONE_REGEX = re.compile(r"^992\d{9}$")
COMPANY_ITN_REGEX = re.compile(r"^(\d{9}|\d{12})$")
COMPANY_URL_MAX_LENGTH = 2000

VAT_RATE_MIN_WHEN_ENABLED = Decimal("0.01")
VAT_RATE_MAX = Decimal("99.99")

type ATCompanyName = Annotated[
    ATSingleLineStr,
    StringConstraints(
        min_length=1, max_length=COMPANY_NAME_MAX_LENGTH, strip_whitespace=True
    ),
]

type ATCompanyPhone = Annotated[
    str,
    StringConstraints(pattern=COMPANY_PHONE_REGEX.pattern, strip_whitespace=True),
]

type ATCompanyItn = Annotated[
    str,
    StringConstraints(pattern=COMPANY_ITN_REGEX.pattern, strip_whitespace=True),
]

type ATHttpsUrl = Annotated[
    str,
    StringConstraints(
        max_length=COMPANY_URL_MAX_LENGTH,
        pattern=r"^https://\S+$",
        strip_whitespace=True,
    ),
]


def _known_timezone(value: str) -> str:
    if value not in available_timezones():
        raise ValueError("Неизвестный часовой пояс (IANA)")

    return value


type ATTimezone = Annotated[str, AfterValidator(_known_timezone)]


class CompanyUpdateDTO(BasePydanticModel):
    """Full state: what the form shows is what is saved, so an absent optional
    field clears it. `status` is not here -- v1 let a user flip it with the
    rest of the form, which is not an edit of the company's data."""

    name: ATCompanyName
    description: Optional[
        Annotated[
            str,
            StringConstraints(
                max_length=COMPANY_DESCRIPTION_MAX_LENGTH, strip_whitespace=True
            ),
        ]
    ] = None
    phone: Optional[ATCompanyPhone] = None
    phone_two: Optional[ATCompanyPhone] = None
    email: Optional[ATEmail] = None
    itn: Optional[ATCompanyItn] = None
    address: Annotated[
        str,
        StringConstraints(max_length=COMPANY_ADDRESS_MAX_LENGTH, strip_whitespace=True),
    ] = ""
    logo_id: Optional[ID_T] = None


class CompanyUpdateCommand(CompanyUpdateDTO, Command): ...


class CompanyDetailQuery(Query): ...


class CompanyLogoDTO(msgspec.Struct):
    id: ID_T
    original: Optional[str]
    thumbnail: Optional[str]
    medium: Optional[str]


class CompanyCurrencyDTO(msgspec.Struct):
    id: ID_T
    name: str
    short_name: str


class CompanyDetailDTO(msgspec.Struct):
    id: ID_T
    name: str
    nick: str
    description: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    phone_two: Optional[str]
    itn: Optional[str]
    address: str
    status: int
    is_active: bool
    phone_confirmed: bool
    logo: Optional[CompanyLogoDTO]
    currency: Optional[CompanyCurrencyDTO]
    created_at: datetime
    updated_at: datetime


class CompanySettingsDTO(msgspec.Struct):
    """The company defaults as every route returns them. A key never saved reads
    as its default."""

    decimal_places: int = 2
    # 1 = FIFO, 2 = average.
    costing_method: int = 1
    business_orientation: Optional[int] = None
    marketplace_url: Optional[str] = None
    vat_enabled: bool = False
    # A decimal as a string.
    vat_rate: str = "0"
    timezone: str = "Asia/Dushanbe"


class CompanyDefaultsUpdateDTO(BasePydanticModel):
    """Full state of the `defaults` block of the company settings. Keys the
    block holds beyond these (other modules') are kept as they are."""

    decimal_places: Annotated[int, Field(ge=2, le=3)]
    # 1 = FIFO, 2 = average (v1 values).
    costing_method: Annotated[int, Field(ge=1, le=2)]
    business_orientation: Optional[BusinessOrientationEnum] = None
    marketplace_url: Optional[ATHttpsUrl] = None
    vat_enabled: bool
    vat_rate: Annotated[
        Decimal, Field(ge=0, le=VAT_RATE_MAX, max_digits=4, decimal_places=2)
    ]
    timezone: ATTimezone

    @model_validator(mode="after")
    def _vat_rate_when_enabled(self) -> "CompanyDefaultsUpdateDTO":
        if self.vat_enabled and self.vat_rate < VAT_RATE_MIN_WHEN_ENABLED:
            raise ValueError("Величина НДС не должна быть меньше 0.01")

        return self


class CompanyDefaultsUpdateCommand(CompanyDefaultsUpdateDTO, Command): ...
