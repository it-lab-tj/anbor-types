from typing import Annotated, Optional

from pydantic import Field, StringConstraints, model_validator

from anbor_types import BasePydanticModel, Command
from anbor_types.common.annotated import ATSingleLineStr
from anbor_types.public_access.enums import PublicLinkContentTypeEnum

PUBLIC_LINK_REF_ID_MAX_LENGTH = 255
PUBLIC_LINK_MIN_MINUTES = 10
PUBLIC_LINK_MAX_MINUTES = 7 * 24 * 60


class PublicLinkCreateDTO(BasePydanticModel):
    """Either single-use or living `minutes_surcharge` minutes, never both."""

    content_type: PublicLinkContentTypeEnum
    # A slug for catalog entries, a vendor code for documents.
    ref_id: Annotated[
        ATSingleLineStr,
        StringConstraints(min_length=1, max_length=PUBLIC_LINK_REF_ID_MAX_LENGTH),
    ]
    is_disposal: bool
    minutes_surcharge: Optional[
        Annotated[int, Field(ge=PUBLIC_LINK_MIN_MINUTES, le=PUBLIC_LINK_MAX_MINUTES)]
    ] = None

    @model_validator(mode="after")
    def _one_lifetime(self) -> "PublicLinkCreateDTO":
        if self.is_disposal and self.minutes_surcharge is not None:
            raise ValueError("Для одноразовой ссылки нельзя указывать время")

        if not self.is_disposal and self.minutes_surcharge is None:
            raise ValueError("Укажите время действия ссылки")

        return self


class PublicLinkCreateCommand(PublicLinkCreateDTO, Command): ...
