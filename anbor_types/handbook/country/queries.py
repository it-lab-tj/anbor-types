from typing import Annotated, Optional

from anbor_types import ListQuery
from anbor_types.api.annotated import ATSearch
from anbor_types.api.filter_specs import AFStatus
from anbor_types.utils.filter import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class CountryListQuery(ListQuery, metaclass=FilterMeta):
    # Matches the global country's name.
    search: Annotated[Optional[ATSearch], FilterSpec.string()] = None
    status: AFStatus


class DefaultCountryListQuery(ListQuery, metaclass=FilterMeta):
    # Matches the country name or its dial code.
    search: Annotated[Optional[ATSearch], FilterSpec.string()] = None
