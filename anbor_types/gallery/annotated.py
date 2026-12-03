from typing import Annotated

from pydantic import StringConstraints

from anbor_types.common.annotated import ATSingleLineStr
from anbor_types.common.constraints import NAME_REGEX
from anbor_types.gallery.constraints import (
    FOLDER_NAME_MAX_LENGTH,
    IMAGE_NAME_MAX_LENGTH,
    IMAGE_URL_MAX_LENGTH,
)

type ATFolderName = Annotated[
    str,
    StringConstraints(
        min_length=1,
        max_length=FOLDER_NAME_MAX_LENGTH,
        pattern=NAME_REGEX.pattern,
        strip_whitespace=True,
    ),
]

# File names carry brackets, quotes and other punctuation; the shape rule is
# only "one line".
type ATImageName = Annotated[
    ATSingleLineStr,
    StringConstraints(
        min_length=1, max_length=IMAGE_NAME_MAX_LENGTH, strip_whitespace=True
    ),
]

type ATImageUrl = Annotated[
    str,
    StringConstraints(
        max_length=IMAGE_URL_MAX_LENGTH,
        pattern=r"^https?://\S+$",
        strip_whitespace=True,
    ),
]
