from typing import Annotated

from pydantic import StringConstraints

from anbor_types import Command
from anbor_types.common.annotated import ATSingleLineStr

SYSTEM_EMAIL_SUBJECT_MAX_LENGTH = 200
SYSTEM_EMAIL_MESSAGE_MAX_LENGTH = 5000


class SystemEmailSendCommand(Command):
    """A message from the landing page. The recipient is the server's, never the
    caller's."""

    # One line: it becomes a mail header.
    subject: Annotated[
        ATSingleLineStr,
        StringConstraints(min_length=1, max_length=SYSTEM_EMAIL_SUBJECT_MAX_LENGTH),
    ]
    message: Annotated[
        str,
        StringConstraints(min_length=1, max_length=SYSTEM_EMAIL_MESSAGE_MAX_LENGTH),
    ]
