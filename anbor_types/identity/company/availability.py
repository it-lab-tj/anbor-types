"""Is a value still free to use."""

from anbor_types import BasePydanticModel, Query
from anbor_types.identity.annotated import ATCompanyNick
from anbor_types.identity.company.profile import ATCompanyPhone


class AvailabilityDTO(BasePydanticModel):
    available: bool


class CompanyNickAvailabilityQuery(Query):
    nick: ATCompanyNick


class CompanyPhoneAvailabilityQuery(Query):
    """Free means no company but the caller's own holds it."""

    phone: ATCompanyPhone
