from typing import Annotated

from pydantic import Field

from anbor_types.common.annotated import ATName
from anbor_types.warehouse.constraints import SUBJECT_NAME_MAX_LENGTH

type ATSubjectName = Annotated[ATName, Field(max_length=SUBJECT_NAME_MAX_LENGTH)]
