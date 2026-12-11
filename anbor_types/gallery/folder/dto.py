from datetime import datetime
from typing import Optional

import msgspec

from anbor_types import ID_T, BasePydanticModel
from anbor_types.common.enums import StatusEnum
from anbor_types.gallery.annotated import ATFolderName
from anbor_types.identity.user.dto import AuthorInfoShortDTO


class FolderCreateDTO(BasePydanticModel):
    name: ATFolderName


class FolderUpdateDTO(FolderCreateDTO): ...


class FolderListDTO(msgspec.Struct):
    id: ID_T
    name: str
    slug: str
    status: StatusEnum
    images_count: int
    created_by: Optional[AuthorInfoShortDTO]
    updated_by: Optional[AuthorInfoShortDTO]
    created_at: datetime
    updated_at: datetime


class FolderDetailedDTO(FolderListDTO):
    # No images here: they are listed on the image route with `folder_id`.
    ...


class GalleryCountsDTO(msgspec.Struct):
    folder_count: int
    image_count: int
    # Whoever last touched the most recently updated folder; None without folders.
    user: Optional[AuthorInfoShortDTO]
    updated_at: Optional[datetime]
