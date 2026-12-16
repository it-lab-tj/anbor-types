from typing import Annotated, Optional

from pydantic import StringConstraints, model_validator

from anbor_types import ID_T, BasePydanticModel, Command
from anbor_types.common.annotated import ATPassword
from anbor_types.identity.constants import OtpKindEnum
from anbor_types.identity.user.dto import (
    StaffMemberCreateDTO,
    StaffMemberUpdateDTO,
    UserConfirmationRequestDTO,
    UserAuthMeta,
    UserSessionsLogoutDTO,
)
from anbor_types.identity.annotated import ATUserUsername

# --------------------------------------------------------------------------- #
# Common, kind-agnostic user commands
# (reusable by any user kind, not just staff)
# --------------------------------------------------------------------------- #


class UserConfirmationCommand(UserConfirmationRequestDTO, Command):
    """Confirm a one-time code for a user.

    `kind` is set by the route, not the request body — otherwise a caller could
    present an invitation token as, say, a phone confirmation and trigger the
    wrong side effect.
    """

    kind: OtpKindEnum


class UserResendConfirmationCommand(Command):
    user_id: ID_T


class UserToggleStatusCommand(Command):
    id: ID_T


PUSH_TOKEN_MAX_LENGTH = 4096
PUSH_TOKEN_REGEX = r"^[A-Za-z0-9_:\-]+$"

type ATPushToken = Annotated[
    str,
    StringConstraints(
        min_length=1, max_length=PUSH_TOKEN_MAX_LENGTH, pattern=PUSH_TOKEN_REGEX
    ),
]


class SetMyPushTokenCommand(Command):
    """FCM token of the caller's CURRENT session; None stops pushes to it."""

    push_token: Optional[ATPushToken] = None


class UserSetPasswordCommand(Command):
    """The caller changes their own password. The user is the context's, never a
    body field, so this cannot be aimed at someone else."""

    old_password: ATPassword
    new_password: ATPassword
    password_confirmation: ATPassword

    @model_validator(mode="after")
    def _confirmed(self) -> "UserSetPasswordCommand":
        if self.new_password != self.password_confirmation:
            raise ValueError("Пароли не совпадают")

        return self


class UserLoginCommand(Command):
    username: ATUserUsername
    password: ATPassword
    meta: UserAuthMeta


class UserSessionRefreshCommand(Command):
    refresh: Annotated[
        str,
        StringConstraints(max_length=1000, strip_whitespace=True),
    ]

    meta: UserAuthMeta


# --------------------------------------------------------------------------- #
# Staff-specific management commands
# --------------------------------------------------------------------------- #


class StaffMemberCreateCommand(StaffMemberCreateDTO, Command): ...


class StaffMemberUpdateCommand(StaffMemberUpdateDTO, Command):
    id: ID_T


class StaffMemberDeleteCommand(BasePydanticModel, Command):
    id: ID_T


class UserSessionsLogoutCommand(UserSessionsLogoutDTO, Command):
    pass
