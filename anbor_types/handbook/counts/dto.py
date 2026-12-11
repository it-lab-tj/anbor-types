from datetime import datetime
from typing import Annotated, List, Optional, Union

import msgspec

from anbor_types import ID_T
from anbor_types.gallery.folder.dto import GalleryCountsDTO
from anbor_types.handbook.favorite.dto import FavoriteDTO


class HandbookCountUserDTO(msgspec.Struct):
    id: ID_T
    avatar: Optional[str]
    first_name: str
    last_name: str


class HandbookCountDTO(msgspec.Struct):
    count: int
    active_count: int
    inactive_count: int
    # Whoever last touched the most recently updated row; None for an empty set.
    user: Optional[HandbookCountUserDTO]
    updated_at: Optional[datetime]


class HandbookCountsDTO(msgspec.Struct):
    """Keys are v1's (lower-cased model names), kept for the clients that read them."""

    category: HandbookCountDTO
    country: HandbookCountDTO
    jobposition: HandbookCountDTO
    staffmember: HandbookCountDTO
    measurementunit: HandbookCountDTO
    region: HandbookCountDTO
    currency: HandbookCountDTO
    project: HandbookCountDTO
    exchangerate: HandbookCountDTO
    cashdesk: HandbookCountDTO
    operatingexpense: HandbookCountDTO
    tag: HandbookCountDTO
    # Performer subjects only.
    counterparty: HandbookCountDTO
    # None when the caller pinned nothing.
    favorites: Optional[List[FavoriteDTO]]
    # Connected platform modules: `count` and `active_count` are the connected
    # ones, `inactive_count` the offered ones the company has not connected.
    module: HandbookCountDTO
    gallery: Annotated[
        Union[GalleryCountsDTO, msgspec.UnsetType],
        msgspec.Meta(description="Omitted when the caller lacks gallery.read."),
    ]
