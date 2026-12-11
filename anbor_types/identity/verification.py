"""Verifying a phone or an email. The user is always the context's and the company
the caller's own, so none of these can be aimed at someone else."""

from anbor_types import BasePydanticModel, Command
from anbor_types.identity.annotated import ATContactKind, ATOtp


class VerificationSentDTO(BasePydanticModel):
    """Seconds, for the client's countdowns."""

    expires_in: int
    resend_in: int


class ContactVerificationConfirmDTO(BasePydanticModel):
    otp: ATOtp


class MyContactVerificationSendCommand(Command):
    kind: ATContactKind


class MyContactVerificationConfirmCommand(Command):
    kind: ATContactKind
    otp: ATOtp


class CompanyPhoneVerificationSendCommand(Command):
    pass


class CompanyPhoneVerificationConfirmCommand(Command):
    otp: ATOtp
