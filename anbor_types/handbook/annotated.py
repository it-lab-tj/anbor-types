from typing import Annotated

from pydantic import Field, StringConstraints, constr

from anbor_types.common.annotated import ATDatetime, CapitalizeWords
from anbor_types.common.constraints import DATETIME_MAX, DATETIME_MIN, NAME_REGEX
from anbor_types.handbook.constraints import (
    OPERING_EXPENSE_TITLE_MAX_LENGTH,
    MEASUREMENT_UNIT_FULLNAME_MAX_LENGTH,
    MEASUREMENT_UNIT_NAME_MAX_LENGTH,
    PROMOTION_NAME_MAX_LENGTH,
    PROMOTION_NAME_MIN_LENGTH,
    PROJECT_DESCRIPTION_MAX_LENGTH,
    PROJECT_NAME_MAX_LENGTH,
    REGION_NAME_MAX_LENGTH,
)

# TOFIX: constr() inside Annotated is dropped -- this enforces nothing.
type ATPromotionName = Annotated[
    str,
    constr(max_length=PROMOTION_NAME_MAX_LENGTH, min_length=PROMOTION_NAME_MIN_LENGTH),
]


type ATPromotionStart = Annotated[
    ATDatetime,
    Field(
        ge=DATETIME_MIN,
        le=DATETIME_MAX,
    ),
]


type ATPromotionEnd = Annotated[
    ATDatetime,
    Field(
        ge=DATETIME_MIN,
        le=DATETIME_MAX,
    ),
]


type ATRegionName = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=REGION_NAME_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
]


type ATProjectName = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=PROJECT_NAME_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
    CapitalizeWords,
]

# Free text: bounded, no shape to declare.
type ATProjectDescription = Annotated[
    str,
    StringConstraints(max_length=PROJECT_DESCRIPTION_MAX_LENGTH, strip_whitespace=True),
]


type ATMeasurementUnitName = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=MEASUREMENT_UNIT_NAME_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
]

type ATMeasurementUnitFullname = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=MEASUREMENT_UNIT_FULLNAME_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
]


type ATOperatingExpenseTitle = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=OPERING_EXPENSE_TITLE_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
    CapitalizeWords,
]
