from typing import Annotated, Optional

from pydantic import StringConstraints, constr, conlist

from anbor_types import ID_T
from anbor_types.catalog.category.dto import CharValueDTO
from anbor_types.catalog.product import constraints as product_constraints
from anbor_types.catalog import constraints as catalog_enty_constraints
from anbor_types.common import constraints as common_constraints
from anbor_types.common.annotated import ATSingleLineStr, CapitalizeWords

# ===== BASE =====
# TOFIX: every alias in this file except ATCatalogEntryVendorCode wraps
# `constr(...)` inside `Annotated[...]`, which pydantic drops -- so none of them
# enforce anything.
# Use StringConstraints(...); see docs/architecture/validation.md.
type ATCatalogEntryName = Annotated[
    ATSingleLineStr,
    constr(
        max_length=common_constraints.NAME_MAX_LENGTH,
        min_length=common_constraints.NAME_MIN_LENGTH,
        pattern=common_constraints.NAME_REGEX,
    ),
    CapitalizeWords,
]
type ATCategoryName = Annotated[ATSingleLineStr, CapitalizeWords]
type ATCatalogEntryDescription = Annotated[
    Optional[ATSingleLineStr],
    constr(max_length=common_constraints.DESCRIPTION_MAX_LENGTH),
]


# ===== PRODUCT =====
# Only "not blank" is enforced here: ~80% of legacy barcodes are shorter than
# PROFILE_IDENTIFIER_MIN_LENGTH, and re-sending one on update must not fail.
# TODO: enforce PROFILE_IDENTIFIER_MIN_LENGTH / _REGEX once legacy codes are cleaned.
type ATProductProfileIdentifier = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=product_constraints.PROFILE_IDENTIFIER_MAX_LENGTH,
    ),
]
type ATProductProfileCharValues = Annotated[
    list[CharValueDTO],
    conlist(
        item_type=CharValueDTO,
        max_length=product_constraints.PROFILES_MAX_COUNT,
    ),
]
type ATCatalogEntryVendorCode = Annotated[
    str,
    StringConstraints(
        max_length=catalog_enty_constraints.VENDOR_CODE_MAX_LENGTH,
        min_length=catalog_enty_constraints.VENDOR_CODE_MIN_LENGTH,
        pattern=catalog_enty_constraints.VENDOR_CODE_REGEX.pattern,
        strip_whitespace=True,
    ),
]
type ATProductShelfNumber = Annotated[
    str,
    constr(
        max_length=product_constraints.SHELF_NUMBER_MAX_LENGTH,
        min_length=product_constraints.SHELF_NUMBER_MIN_LENGTH,
        pattern=product_constraints.SHELF_NUMBER_REGEX,
        strip_whitespace=True,
    ),
]
type ATProductImages = Annotated[
    list[ID_T], conlist(item_type=ID_T, max_length=product_constraints.IMAGES_MAX_COUNT)
]

# ====== FILE =======

type ATFileName = Annotated[
    ATSingleLineStr,
    constr(
        max_length=common_constraints.NAME_MAX_LENGTH,
        min_length=common_constraints.NAME_MIN_LENGTH,
        pattern=common_constraints.NAME_REGEX,
    ),
]
