from typing import Annotated, Optional

from anbor_types import ID_T, ListQuery
from anbor_types.api.filter_specs import AFStatus
from anbor_types.utils.filter.meta import FilterMeta
from anbor_types.utils.filter.types import FilterSpec


class ExchangeRateShortListQuery(ListQuery, metaclass=FilterMeta):
    status: AFStatus


class ExchangeRateListQuery(ListQuery, metaclass=FilterMeta):
    """Newest first: the first row per currency is its current rate."""

    target_currency_id: Annotated[Optional[ID_T], FilterSpec.identifier()] = None
