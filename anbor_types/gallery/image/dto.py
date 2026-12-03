from datetime import datetime
from typing import Annotated, List, Optional

import msgspec
from pydantic import Field, model_validator

from anbor_types import ID_T, BasePydanticModel
from anbor_types.gallery.annotated import ATImageName, ATImageUrl
from anbor_types.gallery.constraints import IMAGE_MOVE_MAX_COUNT
from anbor_types.identity.user.dto import AuthorInfoShortDTO


class ImageCreateDTO(BasePydanticModel):
    folder_id: ID_T
    # None: taken from the file name.
    name: Optional[ATImageName] = None
    # Exactly one source: a file already in the object bucket, or a URL to fetch.
    file_id: Optional[ID_T] = None
    original_url: Optional[ATImageUrl] = None

    @model_validator(mode="after")
    def _one_source(self) -> "ImageCreateDTO":
        if (self.file_id is None) == (self.original_url is None):
            raise ValueError("Укажите либо file_id, либо original_url")

        return self


class ImageUpdateDTO(BasePydanticModel):
    """Full state. A new `file_id` replaces the picture (a crop); None keeps it."""

    folder_id: ID_T
    name: ATImageName
    file_id: Optional[ID_T] = None


type ATImageIds = Annotated[
    List[ID_T], Field(min_length=1, max_length=IMAGE_MOVE_MAX_COUNT)
]


class ImageMoveDTO(BasePydanticModel):
    image_ids: ATImageIds
    folder_id: ID_T


class ImageListDTO(msgspec.Struct):
    id: ID_T
    name: str
    folder_id: ID_T
    original: Optional[str]
    original_url: Optional[str]
    thumbnail: Optional[str]
    medium: Optional[str]
    created_by: Optional[AuthorInfoShortDTO]
    created_at: datetime
    updated_at: datetime


class ImageDetailedDTO(ImageListDTO):
    updated_by: Optional[AuthorInfoShortDTO]
    cropped_by: Optional[AuthorInfoShortDTO]
    cropped_at: Optional[datetime]
    name_updated_by: Optional[AuthorInfoShortDTO]
    name_updated_at: Optional[datetime]
    previous_name: Optional[str]
    moved_by: Optional[AuthorInfoShortDTO]
    moved_at: Optional[datetime]
    previous_folder_id: Optional[ID_T]
