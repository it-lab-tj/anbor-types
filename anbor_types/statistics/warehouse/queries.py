from datetime import date
from decimal import Decimal
from typing import Annotated, Optional, Tuple

from anbor_types import ListQuery, Query
from anbor_types.common.annotated import ATDatetimeRN
from anbor_types.utils.filter.meta import FilterMeta
from anbor_types.utils.filter.types import FilterSpec

# The reporting window the best-selling top is read through. Spelled
# `date__rn` because that is the name every other report's period filter
# carries, and the frontend sends one filter for the whole dashboard; `field`
# names the column it actually means, since `business_document` has no `date`.
InventoryAnalyticsPeriod = Annotated[
    Tuple[Optional[date], Optional[date]],
    FilterSpec.date_range(
        field="shipped_at",
        both_required=True,
        description="Период отчёта, обе границы обязательны: `ГГГГ-ММ-ДД,ГГГГ-ММ-ДД`",
    ),
]

# A bound on the units SUMMED per product over the window, not on one line's
# count. No column carries that sum, so the repository applies it itself and
# `parse_filters` is never called on this query.
InventoryAnalyticsSoldCountRange = Annotated[
    Tuple[Optional[Decimal], Optional[Decimal]],
    FilterSpec.numeric_range(
        base_type=Decimal,
        gte=Decimal(0),
        description=(
            "Сколько единиц продано за период: `мин,макс`. "
            "Одну из границ можно опустить: `10,` или `,100`"
        ),
    ),
]


class InventoryAnalyticsOverviewQuery(Query): ...


class InventoryAnalyticsCategoryFlowQuery(Query): ...


class InventoryAnalyticsLiquidQuery(ListQuery, metaclass=FilterMeta):
    date__rn: InventoryAnalyticsPeriod
    sold_count__rn: InventoryAnalyticsSoldCountRange = None


class InventoryAnalyticsIlliquidQuery(ListQuery):
    """Pagination only.

    Staleness is measured back from now(), so there is no window to pass: a
    period filter could only move the threshold, and a report of "what is
    sitting on the shelf today" has no use for that. It carried a `date__rn`
    until 2026-11-03.
    """


class InventoryAnalyticsCashFlowQuery(Query, metaclass=FilterMeta):
    created_at__rn: ATDatetimeRN


class PerformerDocumentSummaryQuery(Query, metaclass=FilterMeta):
    shipped_at__rn: ATDatetimeRN
