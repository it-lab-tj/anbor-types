from enum import StrEnum
from typing import Annotated, List

import msgspec
from pydantic import Field, field_validator

from anbor_types import ID_T, BasePydanticModel


class FavoriteTitleEnum(StrEnum):
    """The handbook sections a user can pin. Values are what v1 stored."""

    CATEGORY = "Category"
    COUNTRY = "Country"
    JOB_POSITION = "JobPosition"
    STAFF_MEMBER = "StaffMember"
    MEASUREMENT_UNIT = "MeasurementUnit"
    REGION = "Region"
    CURRENCY = "Currency"
    PROJECT = "Project"
    EXCHANGE_RATE = "ExchangeRate"
    GALLERY = "Gallery"
    CASH_DESK = "CashDesk"


type ATFavoriteTitles = Annotated[
    List[FavoriteTitleEnum], Field(min_length=1, max_length=len(FavoriteTitleEnum))
]


class FavoriteToggleDTO(BasePydanticModel):
    titles: ATFavoriteTitles

    @field_validator("titles")
    @classmethod
    def _unique(cls, value: List[FavoriteTitleEnum]) -> List[FavoriteTitleEnum]:
        # A title twice would toggle on and straight back off.
        if len(set(value)) != len(value):
            raise ValueError("Названия не должны повторяться")

        return value


class FavoriteDTO(msgspec.Struct):
    id: ID_T
    title: FavoriteTitleEnum
